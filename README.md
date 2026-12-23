# SCPI checker

What each SCPI command does, which manual page explains it, and a script that checks the commands line by line on your own instrument.

## Instruments

Click a series to see its commands.

| Maker | Series | Verified on | Firmware | Date | Status | Commands |
|---|---|---|---|---|---|---|
| Agilent | [53131A / 53132A counter](instruments/agilent/53131a-53132a) | 53132A | 4613 | 2026-11-20 | verified | 72 |
| Keysight | [InfiniiVision 3000 X-Series](instruments/keysight/infiniivision-3000-x-series) | DSO-X 3024A | 02.50.2019022736 | 2026-11-05 | partly-verified | 158 |
| Rigol | [MSO5000 Series](instruments/rigol/mso5000-series) | MSO5354 | 00.01.03.03.00 | 2026-11-19 | verified | 77 |
| Siglent | [SDS1000X-E, four-channel models](instruments/siglent/sds1000x-e-series) | SDS1104X-E | 8.1.6.1.37R17 | 2026-11-16 | verified | 54 |
| Tektronix | [AFG3000 Series](instruments/tektronix/afg3000-series) | AFG3102 | 3.2.3 | 2026-11-23 | verified | 36 |
| Tektronix | [3 Series MDO](instruments/tektronix/3-series-mdo) | MDO34 | 1.12.15, 1.19.13, 1.21.1 | 2026-12-18 | verified | 119 |
| Tektronix | [2 Series MSO](instruments/tektronix/2-series-mso) | none yet |  |  | not-verified | 66 |
| Tektronix | [MSO4000 / DPO4000 Series](instruments/tektronix/mso4000-dpo4000-series) | DPO4104 | 2.48, 2.68 | 2026-11-16 | verified | 74 |
| Tektronix | [MSO4000B / DPO4000B and MDO3000 Series](instruments/tektronix/mso4000b-dpo4000b-mdo3000-series) | MSO4104B, MDO3104 | 3.22, 1.30 | 2026-12-04 | verified | 119 |
| Tektronix | [DPO70000 Series](instruments/tektronix/dpo70000-series) | DPO70404 | 5.3.5 Build 22 | 2026-12-01 | verified | 75 |
| Tektronix | [4, 5 and 6 Series MSO](instruments/tektronix/4-5-6-series-mso) | MSO44, MSO64, MSO54, MSO68B | 2.12.8.3595, 2.6.38.1348, 2.30.14 | 2026-12-16 | verified | 93 |
| Tektronix | [TDS1000 / TDS2000 and B Series](instruments/tektronix/tds1000-tds2000-series) | TDS2024B | 22.01 | 2026-04-08 | partly-verified | 40 |
| Tektronix | [TDS3000B Series](instruments/tektronix/tds3000b-series) | TDS3054B, TDS3034B | 3.35, 3.41 | 2026-11-20 | verified | 75 |

| Status | Meaning |
|---|---|
| verified | The commands were sent to the model and firmware shown. Self calibrations, self tests and similar may not have been. |
| partly-verified | Some commands could not be confirmed. The notes on the page say why. |
| not-verified | Written from a manual and not yet sent to an instrument. |

Verified means the instrument accepted the command. It does not mean a reading was checked for accuracy. These are commonly used commands, not every command in each manual.

### Models that have not been tried

Commands are written for a whole series, not for one model. In theory, what worked on one model works on the others in its series, but it has only been confirmed on the models under *Verified on*. Be aware of what can differ:

- **Options.** Commands for a built-in generator, voltmeter or digital channels are refused when the option is not installed. `check` leaves them out.
- **Channels.** A two-channel model has no channel 3 or 4.
- **Ranges.** A value one model takes can be out of range on another with a different bandwidth or sample rate.
- **Firmware.** The same model can accept a command on one version and refuse it on another.

Run `check` on yours before you rely on a command.

## How it is organized

```
instruments/
  <maker>/
    <series>/
      README.md      the page you see: properties, firmware, commands by group
      commands.csv   the same commands as a spreadsheet, read by the script
_templates/          copy this folder to add an instrument
scpi_check.py        looks commands up and checks them on an instrument
```

## Use the script

Looking commands up needs only Python 3.10 or newer:

    python scpi_check.py list
    python scpi_check.py show MSO44 trigger level

Checking an instrument also needs [PyVISA](https://pyvisa.readthedocs.io) (`pip install pyvisa`) and a VISA library such as NI-VISA:

    python scpi_check.py check
    python scpi_check.py check --step
    python scpi_check.py check --writes --out results.csv

It works out which instrument you have from its `*IDN?` reply. If more than one is connected, name the model (`check MSO44`) or give the address (`check --resource GPIB0::3::INSTR`). LAN instruments often need the address.

| Result | Meaning |
|---|---|
| OK | The instrument took it and reported no error |
| REFUSED | The instrument reported an error; its own words are shown |
| NO ANSWER | Nothing came back in time |
| CHANGED | Sending a setting's own value back changed it |
| NO OPTION | The command needs an option this instrument does not have |
| NOT SENT | Resets, self calibrations and similar are never sent |

A refusal does not always mean the command is wrong. It may need another setting first.

A value near `9.9E+37` means the instrument had no reading to give, for example a measurement with no signal. The command itself worked.

### Options

The script asks the instrument which options it has, and leaves out the commands for the ones it does not. `*OPT?` does not always list everything, so when an option is not listed, the script sends one of its queries. If that is refused, the rest are not sent and show as NO OPTION.

### What it does to your instrument

- Without an address, `check` sends `*IDN?` to everything VISA lists, to find the one to check.
- `check` then sends queries, and clears the error list (`*CLS`) before each one.
- `--writes` reads each setting and sends the same value back. Outputs, output levels, impedance and the reference clock are never written.
- Serial numbers are hidden in what it prints and saves.
- It uses channel 1, measurement 1 and digital line 0.
- Don't run it while the instrument is in use, or connected to something a setting could harm.

## Reading the commands

- Capitals are the short form: `CH1:SCAle` can be sent as `CH1:SCA`.
- `{ch}` is a channel number. Other names in braces are values you fill in.
- `Page` is the page number printed in the manual. `commands.csv` also has the PDF page, and says which rows the script may send (`auto check`) and which option a command needs (`needs`).

## Add an instrument or a correction

1. Copy `_templates/instrument` to `instruments/<maker>/<series>`.
2. Fill in the properties at the top of `README.md` and the rows of `commands.csv`.
3. Give the model, firmware and date you tried it on.

For a correction, open an issue with the model, the firmware and what the instrument answered. Leave out serial numbers and network addresses.

Commands can change with firmware. If yours behaves differently, that is worth reporting too: see the *Firmware differences* section on the Siglent SDS1000X-E, Rigol MSO5000 and Tektronix MSO4000 pages.

## License

MIT. Not affiliated with any instrument maker. Product names belong to their owners. The manuals are not included; get them from the maker's website.
