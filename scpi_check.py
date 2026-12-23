"""Look up SCPI commands, and check them line by line against a real instrument.

    python scpi_check.py list                         the instruments covered
    python scpi_check.py show MSO44 trigger           look commands up, no instrument needed
    python scpi_check.py check                        send the queries, report what was refused
    python scpi_check.py check --step                 one command at a time, Enter to send
    python scpi_check.py check --writes               also send each setting's own value back

`check` works out the instrument from its *IDN? reply. With more than one
connected, name the model (check MSO44) or give its address with --resource.

`check` changes no setting on purpose. With --writes it reads a setting and
sends the same value back, which shows whether the write is accepted. Rows
marked "no" under "auto check" (resets, self calibrations, self tests, starting
an acquisition and so on) are never sent.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILL = {"{ch}": "1", "{m}": "1", "{d}": "0"}      # channel 1, measurement 1, digital line 0
COMMAND_ERROR, EXECUTION_ERROR, QUERY_ERROR = 0x20, 0x10, 0x04   # *ESR? bits, IEEE 488.2
# Never written, not even with their own value: outputs, output levels, impedance and the reference clock.
NO_WRITE = re.compile(r"OUTP|AUXO|AFG:|WGEN|SOUR\d*:|IMP|TERM|ROSC", re.I)

# The name a maker answers *IDN? with, where it is not the maker's own: a 53132A says HEWLETT-PACKARD.
HP = ("HEWLETT", "AGILENT", "KEYSIGHT")
ANSWERS_AS = {"Agilent": HP, "Keysight": HP}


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
    sys.exit(f"No commands for {name!r}. 'python scpi_check.py list' shows what is covered.")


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


def describe(row: dict, inst: dict) -> str:
    text = "   ".join(x for x in (row["command"], row["query"]) if x)
    where = f"{inst['manual_number']}, p. {row['manual page']}" if row["manual page"] else row["note"]
    return f"{text}\n    {row['what it does']}\n    {where}"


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


def check_row(dev, row: dict, writes: bool, error_query: str | None) -> tuple[str, str, str]:
    """(result, what was sent, what came back) for one row."""
    if row["auto check"] != "yes":
        return "NOT SENT", "", "not safe to send automatically"
    query = fill(row["query"])
    dev.write("*CLS")
    try:
        reply = dev.query(query).strip()
    except Exception as e:
        try:
            dev.clear()
        except Exception:
            pass
        try:
            said = errors(dev, error_query)
        except Exception:
            said = ""
        return ("REFUSED", query, said) if said else ("NO ANSWER", query, str(e))
    said = errors(dev, error_query)
    if said:
        return "REFUSED", query, said
    write = write_back(row, reply) if writes else None
    if write is None:
        return "OK", query, reply
    dev.write(write)
    time.sleep(0.05)
    said = errors(dev, error_query)
    if said:
        return "REFUSED", write, said
    after = dev.query(query).strip()
    if after != reply:
        return "CHANGED", write, f"was {reply}, now {after}"
    return "OK", write, reply


def connect(name: str | None, resource: str | None):
    """The instrument to check, its *IDN? reply and its series. Never picks
    between two: with more than one match it lists them and stops."""
    import pyvisa
    rm = pyvisa.ResourceManager()
    found, others = [], []
    for address in [resource] if resource else rm.list_resources():
        dev = None
        try:
            dev = rm.open_resource(address, timeout=5000)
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
        line = f"    {' '.join(idn.split(',')[:2])}  at  {address}"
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
        sys.exit("\n".join(["More than one found. Pass the address of the one to check with --resource:"] + [f[3] for f in found]))
    said = [f"No {name} found." if name else "No instrument from the list found."]
    if others:
        said += ["These answered:"] + others
    if not resource:
        said.append("If yours is connected but not found, pass its address with --resource. LAN instruments often need this.")
    sys.exit("\n".join(said + ["'python scpi_check.py list' shows what is covered."]))


def check(args) -> int:
    if args.model:
        find(args.model)        # a name that is not covered stops here, before anything is sent
    dev, idn, inst = connect(args.model, args.resource)
    rows = load(inst)
    field = (idn.split(",") + ["", "", "", ""])[:4]
    print(f"{field[0]} {field[1]}, firmware {field[3]}\n{inst['manual']} ({inst['manual_number']})")
    print(f"Table status: {inst['status']}, firmware {inst['firmware']}")
    error_query = "ALLEv?" if inst["maker"] == "Tektronix" and "AFG" not in inst["family"] else "SYSTem:ERRor?"
    done = []
    try:
        for n, row in enumerate(rows, 1):
            if args.step:
                print(f"\n[{n}/{len(rows)}] {describe(row, inst)}")
                if row["auto check"] == "yes":
                    answer = input("    Enter = send, s = skip, q = quit: ").strip().lower()
                    if answer == "q":
                        break
                    if answer == "s":
                        continue
            try:
                result, sent, reply = check_row(dev, row, args.writes, error_query)
            except Exception as e:
                result, sent, reply = "NO ANSWER", fill(row["query"]), str(e)
            done.append({"result": result, "sent": sent, "reply": reply, **row})
            if args.step or result != "NOT SENT":
                print(f"{'    ' if args.step else ''}{result:9s} {sent or row['command'] or row['query']}  ->  {reply[:80]}")
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        dev.close()
    counts = {r: sum(d["result"] == r for d in done) for r in ("OK", "REFUSED", "NO ANSWER", "CHANGED", "NOT SENT")}
    print("\n" + "   ".join(f"{k} {v}" for k, v in counts.items()))
    if args.out and done:
        with Path(args.out).open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(done[0]))
            w.writeheader()
            w.writerows(done)
        print(f"Saved to {args.out}. Replies can hold a serial number: look before you share it.")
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
    if args.do == "list":
        for inst in instruments():
            print(f"{inst['name']}: {inst['commands']} commands, {inst['status']}\n    {', '.join(inst['models'])}")
        return 0
    if args.do == "show":
        inst = find(args.model)
        rows = [r for r in load(inst) if all(w.lower() in " ".join(r.values()).lower() for w in args.words)]
        print("\n\n".join(describe(r, inst) for r in rows) or "Nothing found.")
        return 0
    return check(args)


if __name__ == "__main__":
    sys.exit(main())
