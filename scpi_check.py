"""Look up SCPI commands, and check them line by line against a real instrument.

    python scpi_check.py list                         the instruments covered
    python scpi_check.py show MSO44 trigger           look commands up, no instrument needed
    python scpi_check.py check                        send the queries, report what was refused
    python scpi_check.py check --step                 one command at a time, Enter to send
    python scpi_check.py check --writes               also send each setting's own value back

Installed with pip, type scpi-commands in place of python scpi_check.py.

`check` works out the instrument from its *IDN? reply. With more than one
connected, name the model (check MSO44) or give its address with --resource.

`check` changes no setting on purpose. With --writes it reads a setting and
sends the same value back, which shows whether the write is accepted. Rows
marked "no" under "auto check" (resets, self calibrations, self tests, starting
an acquisition and so on) are never sent.

Commands for an option the instrument does not have are left out too. Serial
numbers are hidden in what it prints and saves.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
# What to type to run this, for the advice it prints: the pip command, or the script itself.
PROGRAM = "python scpi_check.py" if Path(sys.argv[0]).suffix == ".py" else "scpi-commands"
FILL = {"{ch}": "1", "{m}": "1", "{d}": "0"}      # channel 1, measurement 1, digital line 0
QUICK, FULL = 1000, 5000                          # ms to wait for a reply
SCAN = 2000                                       # the same, while looking for the instrument: GPIB can stretch it several times
COMMAND_ERROR, EXECUTION_ERROR, QUERY_ERROR = 0x20, 0x10, 0x04   # *ESR? bits, IEEE 488.2
# Never written, not even with their own value: outputs, output levels, impedance and the reference clock.
NO_WRITE = re.compile(r"OUTP|AUXO|AFG:|WGEN|SOUR\d*:|IMP|TERM|ROSC", re.I)

# What an instrument says about a command whose option is not there: Tektronix, then Keysight.
NOT_THERE = re.compile(r"command error|-241|hardware missing", re.I)
# The name a maker answers *IDN? with, where it is not the maker's own: a 53132A says HEWLETT-PACKARD.
HP = ("HEWLETT", "AGILENT", "KEYSIGHT")
ANSWERS_AS = {"Agilent": HP, "Keysight": HP}
MEANING = {"OK": "taken, no error", "REFUSED": "the instrument reported an error", "NO ANSWER": "nothing came back in time",
           "CHANGED": "sending its own value back changed it", "NO OPTION": "needs an option it does not have",
           "NOT SENT": "never sent by the script"}
COLOR = {"OK": "32", "REFUSED": "31", "NO ANSWER": "31", "CHANGED": "33", "NO OPTION": "36", "NOT SENT": "90"}
BOLD, TITLE = "1", "1;36"


def paint(text: str, code: str) -> str:
    """Color, only on a real terminal: a file or a pipe gets plain text."""
    return f"\x1b[{code}m{text}\x1b[0m" if code and sys.stdout.isatty() and "NO_COLOR" not in os.environ else text


def draw(line: str) -> None:
    """Print a line of a table, with + - | where the terminal has no box characters."""
    try:
        "─│┼".encode(sys.stdout.encoding or "ascii")
    except UnicodeEncodeError:
        line = line.translate(str.maketrans("┌┐└┘├┤┬┴┼─│", "+++++++++-|"))
    print(line)


def wrap(text: str, size: int) -> list[str]:
    """Lines of at most `size`, broken at spaces and after the : , ; in a command."""
    lines = []
    for part in text.split("\n"):
        line = ""
        for bit in re.findall(r" +|[^ :,;]*[:,;]+|[^ :,;]+", part):
            if line and len(line) + len(bit.rstrip()) > size:
                lines.append(line.rstrip())
                line, bit = "", bit.lstrip()
            while len(bit) > size:
                lines.append(bit[:size])
                bit = bit[size:]
            line += bit
        lines.append(line.rstrip())
    return [x.replace("\u00a0", " ") for x in lines]


class Table:
    """A table drawn one row at a time, so results show as they come in. It fits
    the terminal: the last column takes what is left, at least `last`, and long
    text wraps in its cell."""

    def __init__(self, *wanted: int, last: int = 20):
        total = max(50, min(shutil.get_terminal_size((100, 24)).columns - 1, 130))
        widths, room = list(wanted), total - 3 * (len(wanted) + 1) - 1
        while sum(widths) > room - last:
            widths[widths.index(max(widths))] -= 1
        self.widths = widths + [room - sum(widths)]
        self.above = None

    def _rule(self, below: str | None) -> None:
        up, down = self.above == "row", below == "row"
        joint = "┼" if up and down else "┴" if up else "┬" if down else "─"
        left, right = "┌┐" if self.above is None else "└┘" if below is None else "├┤"
        draw(left + joint.join("─" * (w + 2) for w in self.widths) + right)
        self.above = below

    def band(self, text: str, code: str = TITLE) -> None:
        """One cell across the whole table: a title, or the name of a group."""
        self._rule("band")
        size = sum(self.widths) + 3 * (len(self.widths) - 1)
        for line in wrap(text, size):
            draw(f"│ {paint(line.ljust(size), code)} │")

    def row(self, *cells: str, codes: tuple = (), rule: bool = False) -> None:
        if self.above != "row" or rule:
            self._rule("row")
        columns = [wrap(c, w) for c, w in zip(cells, self.widths)]
        codes = tuple(codes) + ("",) * len(cells)
        for n in range(max(map(len, columns))):
            draw("│ " + " │ ".join(paint((c[n] if n < len(c) else "").ljust(w), code)
                                   for c, w, code in zip(columns, self.widths, codes)) + " │")

    def head(self, *cells: str) -> None:
        self.row(*cells, codes=(BOLD,) * len(cells))

    def close(self) -> None:
        if self.above:
            self._rule(None)
            self.above = None


def facts(title: str, pairs: list[tuple[str, str]]) -> None:
    """A titled box of name and value rows; a row with no value is left out."""
    table = Table(max(len(name) for name, _ in pairs))
    table.band(title)
    for name, value in pairs:
        if value:
            table.row(name, value, codes=(BOLD,))
    table.close()


def plain(text: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", text.upper())


def instruments() -> list[dict]:
    """Every instrument page's properties: the lines between its two --- marks."""
    out = []
    for page in sorted((HERE / "instruments").glob("*/*/README.md")):
        block = page.read_text(encoding="utf-8").split("---", 2)[1]
        inst = dict(line.split(": ", 1) for line in block.strip().splitlines())
        inst["models"] = [m.strip() for m in inst["models"].split(",")]
        inst["folder"] = page.parent
        out.append(inst)
    return out


def find(name: str) -> dict:
    """The series a model name (MSO44) or a folder name belongs to."""
    for inst in instruments():
        names = [plain(m) for m in inst["models"]] + [plain(inst["folder"].name)]
        if plain(name) in names:
            return inst
    sys.exit(f"No commands for {name!r}. '{PROGRAM} list' shows what is covered.")


def identify(idn: str) -> dict | None:
    """The series an *IDN? reply belongs to, or None when it is not covered.
    The maker has to match too: Rigol and Tektronix both made an MSO5104."""
    maker, model = (idn.upper().split(",") + [""])[:2]
    for inst in instruments():
        if plain(model) in map(plain, inst["models"]):
            if any(n in maker for n in ANSWERS_AS.get(inst["maker"], (inst["maker"].upper(),))):
                return inst
    return None


def load(inst: dict) -> list[dict]:
    with (inst["folder"] / "commands.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def page_of(row: dict, inst: dict) -> str:
    return f"{inst['manual_number']}, p. {row['manual page']}" if row["manual page"] else row["note"]


def show_list() -> None:
    table, maker = Table(24), None
    table.head("Series", "Models")
    for inst in instruments():
        if inst["maker"] != maker:
            maker = inst["maker"]
            table.band(maker)
        name = inst["name"].removeprefix(maker + " ")
        models = ", ".join(m.replace(" ", "\u00a0") for m in inst["models"])     # keeps DSO-X 3024A on one line
        table.row(f"{name}\n{inst['commands']} commands\n{inst['status']}", models, rule=True)
    table.close()


def show_commands(inst: dict, rows: list[dict]) -> None:
    longest = max(len(x) for r in rows for x in (r["command"], r["query"]))
    table, group = Table(longest, 7, last=24), None
    table.band(f"{inst['name']}\nPages are from the {inst['manual']}, {inst['manual_number']}")
    table.head("Command and query", "Page", "What it does")
    for r in rows:
        if r["group"] != group:
            group = r["group"]
            table.band(group)
        text = r["what it does"] + (f"\nneeds {r['needs']}" if r.get("needs") else "") + (f"\n{r['note']}" if r["note"] else "")
        table.row("\n".join(x for x in (r["command"], r["query"]) if x), r["manual page"] or "none", text, rule=True)
    table.close()


def fill(text: str) -> str:
    for mark, value in FILL.items():
        text = text.replace(mark, value)
    return text


def value_of(reply: str) -> str:
    """The value in a reply, without the header some scopes put in front."""
    m = re.match(r"^:?[A-Za-z][\w:]*[ ]+(.+)$", reply)
    return m.group(1) if m and ":" in reply.split(" ", 1)[0] else reply


def write_back(row: dict, reply: str) -> str | None:
    """The write that sends a setting's own value back, or None when the
    command takes something other than that one value."""
    m = re.fullmatch(r"(\S+) \{\w+\}", row["command"])
    if not m or not row["query"] or NO_WRITE.search(fill(m.group(1))) or fill(m.group(1)).upper() != fill(row["query"]).rstrip("?").upper():
        return None
    value = value_of(reply)
    if not value or "{" in fill(m.group(1)) or len(value) > 60:
        return None
    return f"{fill(m.group(1))} {value}"


def errors(dev, error_query: str | None) -> str:
    """'' when the last command was taken, else what the instrument said."""
    status = int(float(value_of(dev.query("*ESR?").strip())))
    bad = [name for bit, name in ((COMMAND_ERROR, "command error"), (EXECUTION_ERROR, "execution error"),
                                  (QUERY_ERROR, "query error")) if status & bit]
    if not bad:
        return ""
    said = ""
    if error_query:
        try:
            said = dev.query(error_query).strip()
        except Exception as e:
            said = f"error text not read: {e}"
    return f"{', '.join(bad)}: {said}".rstrip(": ")


def ask(dev, query: str, error_query: str | None) -> tuple[str, str]:
    """(result, the reply or what went wrong) for one query.

    A refused query never answers, so after a short wait the error status is
    read instead of waiting longer. No error there means the instrument was only
    slow, and the query is sent again with the full wait. Raw sockets and serial
    ports cannot drop a late reply, so they get the full wait from the start."""
    drops_late_reply = re.match(r"(TCPIP|USB|GPIB)\d*::.*INSTR$", dev.resource_name, re.I)
    for wait in (QUICK, FULL) if drops_late_reply else (FULL,):
        dev.write("*CLS")
        dev.timeout = wait
        try:
            reply = dev.query(query).strip()
        except Exception as e:
            dev.timeout = FULL
            problem = str(e)
            try:
                dev.clear()
            except Exception:
                pass
            try:
                said = errors(dev, error_query)
            except Exception:
                said = ""
            if said and (wait == FULL or not said.startswith("query error")):
                return "REFUSED", said
            continue
        dev.timeout = FULL
        said = errors(dev, error_query)
        return ("REFUSED", said) if said else ("OK", reply)
    return "NO ANSWER", problem


def check_row(dev, row: dict, writes: bool, error_query: str | None) -> tuple[str, str, str]:
    """(result, what was sent, what came back) for one row."""
    if row["auto check"] != "yes":
        return "NOT SENT", "", "not safe to send automatically"
    query = fill(row["query"])
    result, reply = ask(dev, query, error_query)
    write = write_back(row, reply) if writes and result == "OK" else None
    if write is None:
        return result, query, reply
    dev.write(write)
    time.sleep(0.05)
    said = errors(dev, error_query)
    if said:
        return "REFUSED", write, said
    after = dev.query(query).strip()
    if after != reply:
        return "CHANGED", write, f"was {reply}, now {after}"
    return "OK", write, reply


def firmware(idn: str) -> str:
    """The firmware in an *IDN? reply, without the other codes Tektronix puts around it."""
    last = (idn.split(",", 3) + ["", "", ""])[3].strip()
    m = re.search(r"FV:v?(.+?)(?= \S+:|$)", last)
    return m.group(1) if m else last


def hide_serial(query: str, text: str, serial: str) -> str:
    """Results get shared, so serial numbers come out before they are shown or saved."""
    if re.search(r"SER(IAL|NUM)", query, re.I):
        return "(serial number hidden)"
    return text.replace(serial, "(serial number hidden)") if len(serial) > 3 else text


def connect(name: str | None, resource: str | None):
    """The instrument to check, its *IDN? reply and its series. Never picks
    between two: with more than one match it lists them and stops."""
    try:
        import pyvisa
    except ImportError:
        sys.exit("Checking an instrument needs PyVISA. Install it with: pip install pyvisa")
    rm = pyvisa.ResourceManager()
    found, others = [], []
    for address in [resource] if resource else rm.list_resources():
        dev = None
        try:
            dev = rm.open_resource(address, timeout=FULL if resource else SCAN)
            dev.read_termination = dev.write_termination = "\n"
            idn = dev.query("*IDN?").strip()
        except Exception as e:
            if dev is not None:
                dev.close()
            if resource:
                sys.exit(f"{resource} did not answer *IDN?: {e}")
            continue
        inst = identify(idn)
        model = (idn.split(",") + [""])[1]
        line = (" ".join(idn.split(",")[:2]), address)
        if inst and (not name or plain(name) in (plain(model), plain(inst["folder"].name))):
            found.append((dev, idn, inst, line))
        else:
            others.append(line)
            dev.close()
    if len(found) == 1:
        return found[0][:3]
    for dev, *_ in found:
        dev.close()
    if found:
        stop("More than one found. Pass the address of the one to check with --resource:", [f[3] for f in found])
    stop((f"No {name} found." if name else "No instrument from the list found.") + (" These answered:" if others else ""), others,
         "" if resource else "If yours is connected but not found, pass its address with --resource. LAN instruments often need this.",
         f"'{PROGRAM} list' shows what is covered.")


def stop(why: str, answered: list[tuple[str, str]], *advice: str) -> None:
    """Say why nothing was checked, with the instruments that answered, and exit."""
    print(why)
    if answered:
        table = Table(max(len(model) for model, _ in answered + [("Instrument", "")]))
        table.head("Instrument", "Address")
        for n, pair in enumerate(answered):
            table.row(*pair, rule=n == 0)
        table.close()
    for line in filter(None, advice):
        print(line)
    sys.exit(1)


def check(args) -> int:
    if args.model:
        find(args.model)        # a name that is not covered stops here, before anything is sent
    dev, idn, inst = connect(args.model, args.resource)
    rows = load(inst)
    maker, model, serial = (idn.split(",") + ["", ""])[:3]
    error_query = "ALLEv?" if inst["maker"] == "Tektronix" and "AFG" not in inst["family"] else "SYSTem:ERRor?"
    tried = plain(model) in map(plain, inst["verified_on"].split(","))
    options, listed = idn.split(",", 3)[-1], ""         # the TDS3000B lists its modules in *IDN?
    if any(r["query"] == "*OPT?" and r["auto check"] == "yes" for r in rows):
        result, reply = ask(dev, "*OPT?", error_query)
        if result == "OK":
            options, listed = f"{options} {reply}", hide_serial("*OPT?", reply, serial)
    facts(f"{maker} {model}, firmware {firmware(idn)}", [
        ("Manual", f"{inst['manual']} ({inst['manual_number']})"),
        ("Table status", inst["status"]),
        ("Tried on", inst["verified_on"]),
        ("Firmware", inst["firmware"]),
        ("Options", listed),
        ("Note", "" if tried else f"Not tried on the {model.strip()} yet. The same commands should work, but there can be differences.")])
    table, group = Table(9, max(len(fill(r["query"])) for r in rows)), None
    if not args.step:
        table.head("Result", "Sent", "Answer")
    done, missing = [], set()
    try:
        for n, row in enumerate(rows, 1):
            needs = row.get("needs", "")
            skip = needs in missing and row["auto check"] == "yes"
            if args.step:
                print()
                facts(f"{n} of {len(rows)}: {row['group']}", [("Command", row["command"]), ("Query", row["query"]), ("What it does", row["what it does"]),
                                                       ("Manual", page_of(row, inst)), ("Needs", row.get("needs", ""))])
                if row["auto check"] == "yes" and not skip:
                    answer = input("  Enter = send, s = skip, q = quit: ").strip().lower()
                    if answer == "q":
                        break
                    if answer == "s":
                        continue
            if skip:
                result, sent, reply = "NO OPTION", "", f"needs {needs}"
            else:
                try:
                    result, sent, reply = check_row(dev, row, args.writes, error_query)
                except Exception as e:
                    result, sent, reply = "NO ANSWER", fill(row["query"]), str(e)
                # An option can be there without being listed, so the list alone never rules one out.
                if result == "REFUSED" and needs and NOT_THERE.search(reply) and not re.search(rf"\b{needs}\b", options):
                    missing.add(needs)
                    result, reply = "NO OPTION", f"{needs} not found, its other commands are skipped. {reply}"
            if result == "OK":
                reply = hide_serial(sent, reply, serial)
            done.append({"result": result, "sent": sent, "reply": reply, **row})
            answer = reply.split(". ")[0] if result == "NO OPTION" else reply if len(reply) <= 100 else reply[:99] + "…"
            if args.step:
                print(f"  {paint(result, COLOR[result])}  {sent}  {answer}")
            elif sent:
                if row["group"] != group:
                    group = row["group"]
                    table.band(group)
                table.row(result, sent, answer, codes=(COLOR[result],))
    except KeyboardInterrupt:
        table.close()
        print("\nStopped.")
    finally:
        dev.close()
    table.close()
    counts = {r: sum(d["result"] == r for d in done) for r in MEANING}
    print()
    table = Table(9, 5)
    table.head("Result", "Count", "Meaning")
    for n, (result, count) in enumerate(counts.items()):
        table.row(result, str(count), MEANING[result], codes=(COLOR[result] if count else "",), rule=n == 0)
    table.close()
    if args.out and done:
        with Path(args.out).open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(done[0]))
            w.writeheader()
            w.writerows(done)
        print(f"Saved to {args.out}. Serial numbers are hidden. Look it over before you share it.")
    return 1 if counts["REFUSED"] or counts["NO ANSWER"] or counts["CHANGED"] else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    sub.add_parser("list", help="the instruments covered")
    s = sub.add_parser("show", help="look commands up, no instrument needed")
    s.add_argument("model")
    s.add_argument("words", nargs="*", help="only rows holding all of these words")
    c = sub.add_parser("check", help="check the commands against a connected instrument")
    c.add_argument("model", nargs="?", help="only needed when more than one instrument is connected")
    c.add_argument("--resource", help="VISA address, e.g. TCPIP0::192.0.2.10::inst0::INSTR")
    c.add_argument("--step", action="store_true", help="ask before each command")
    c.add_argument("--writes", action="store_true", help="also send each setting's own value back")
    c.add_argument("--out", help="save the results to this CSV file")
    args = ap.parse_args()
    sys.stdout.reconfigure(errors="replace")
    if os.name == "nt":
        os.system("")           # turns color on in the older Windows console
    if args.do == "list":
        show_list()
        return 0
    if args.do == "show":
        inst = find(args.model)
        rows = [r for r in load(inst) if all(w.lower() in " ".join(r.values()).lower() for w in args.words)]
        if rows:
            show_commands(inst, rows)
        else:
            print("Nothing found.")
        return 0
    return check(args)


if __name__ == "__main__":
    sys.exit(main())
