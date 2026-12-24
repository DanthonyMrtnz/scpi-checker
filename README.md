# SCPI commands, tested on real instruments

1,058 SCPI commands for 13 series of oscilloscopes, function generators and counters from Tektronix, Keysight, Rigol, Siglent and Agilent. Twelve of the 13 series were tried on real hardware. Most entries give the page in the programming manual, and each page gives the model and firmware tried.

- **Look up** a command by clicking your instrument below, or from a terminal.
- **Check** the commands on your own instrument with one line.
- **Reuse** the tables: every instrument has a `commands.csv`.

## Instruments

| Maker | Series | Tried on | Commands | Status |
|---|---|---|---|---|
| Agilent | [53131A / 53132A counter](instruments/agilent/53131a-53132a) | 53132A | 72 | verified |
| Keysight | [InfiniiVision 3000 X-Series](instruments/keysight/infiniivision-3000-x-series) | DSO-X 3024A | 158 | partly-verified |
| Rigol | [MSO5000 Series](instruments/rigol/mso5000-series) | MSO5354 | 77 | verified |
| Siglent | [SDS1000X-E, four-channel models](instruments/siglent/sds1000x-e-series) | SDS1104X-E | 54 | verified |
| Tektronix | [AFG3000 Series](instruments/tektronix/afg3000-series) | AFG3102 | 36 | verified |
| Tektronix | [3 Series MDO](instruments/tektronix/3-series-mdo) | MDO34 | 119 | verified |
| Tektronix | [2 Series MSO](instruments/tektronix/2-series-mso) | none yet | 66 | not-verified |
| Tektronix | [MSO4000 / DPO4000 Series](instruments/tektronix/mso4000-dpo4000-series) | DPO4104 | 74 | verified |
| Tektronix | [MSO4000B / DPO4000B and MDO3000 Series](instruments/tektronix/mso4000b-dpo4000b-mdo3000-series) | MSO4104B, MDO3104 | 119 | verified |
| Tektronix | [DPO70000 Series](instruments/tektronix/dpo70000-series) | DPO70404 | 75 | verified |
| Tektronix | [4, 5 and 6 Series MSO](instruments/tektronix/4-5-6-series-mso) | MSO44, MSO64, MSO54, MSO68B | 93 | verified |
| Tektronix | [TDS1000 / TDS2000 and B Series](instruments/tektronix/tds1000-tds2000-series) | TDS2024B | 40 | partly-verified |
| Tektronix | [TDS3000B Series](instruments/tektronix/tds3000b-series) | TDS3054B, TDS3034B | 75 | verified |

- **verified**: the commands were sent to the models shown.
- **partly-verified**: some could not be confirmed. The page says why.
- **not-verified**: from the manual only.

Verified means the instrument accepted the command, not that a reading was accurate.

**Have one of these, or a model not tried yet?** [Tell us how it went](CONTRIBUTING.md#say-you-tried-a-model).

## Why test them?

Firmware updates change what an instrument accepts. Some differences found so far:

| Instrument | Command | Older firmware | Newer firmware |
|---|---|---|---|
| [Rigol MSO5354](instruments/rigol/mso5000-series/README.md#firmware-differences) | `:CURSor:MANual:SOURce?` | answers | error -200, no answer |
| [Siglent SDS1104X-E](instruments/siglent/sds1000x-e-series/README.md#firmware-differences) | `SANU?` | refused on its own | answers |
| [Tektronix DPO4104](instruments/tektronix/mso4000-dpo4000-series/README.md#firmware-differences) | `CALibrate:TEMPerature?` | answers | refused |

## Install

You need [Python](https://www.python.org/downloads/) 3.10 or newer.

```
pip install https://github.com/DanthonyMrtnz/scpi-commands/archive/refs/heads/main.zip
```

To run it without installing, click **Code**, then **Download ZIP**, unzip it, and type `python scpi_check.py` in that folder wherever this page says `scpi-commands`. Looking up commands needs nothing else; checking an instrument also needs `pip install pyvisa`.

## Look up a command

Give your model and what you are looking for:

```
scpi-commands show MSO44 trigger
```

`scpi-commands list` shows every model covered.

## Check your instrument

1. Install [NI-VISA](https://www.ni.com/en/support/downloads/drivers/download.ni-visa.html).
2. Connect the instrument by USB, LAN or GPIB.
3. Read [Before you run it](#before-you-run-it), then type:

```
scpi-commands check
```

It finds your instrument and checks the commands one by one:

```
┌───────────┬──────────────────────────────┬──────────────────────┐
│ Result    │ Sent                         │ Answer               │
├───────────┴──────────────────────────────┴──────────────────────┤
│ Channels                                                        │
├───────────┬──────────────────────────────┬──────────────────────┤
│ OK        │ CH1:BANdwidth?               │ 20.0000E+6           │
│ OK        │ CH1:SCAle?                   │ 1.0000               │
└───────────┴──────────────────────────────┴──────────────────────┘
```

| Add this | To do this |
|---|---|
| `--resource ADDRESS` | give the VISA address, if it is not found (common on LAN) |
| `--step` | approve each command before it is sent |
| `--writes` | also send each setting its own value back |
| `--out results.csv` | save the results as a spreadsheet |

### Before you run it

- Disconnect the inputs, and close other programs that use the instrument.
- `check` only reads settings. It also clears the instrument's error list.
- `--writes` never touches outputs, output levels, input impedance or the reference clock.
- To find your instrument, it sends `*IDN?` to everything VISA lists. Use `--resource` to avoid that.
- Serial numbers are hidden in the results.

### What the results mean

| Result | Meaning |
|---|---|
| OK | The instrument took the command |
| REFUSED | The instrument reported an error. It may need another setting first |
| NO ANSWER | Nothing came back |
| CHANGED | The setting changed when its own value was sent back |
| NO OPTION | Your instrument does not have the option this command needs |
| NOT SENT | Skipped on purpose, such as resets and self calibrations |

An answer near `9.9E+37` means there was no reading to give. The command still worked.

## Reading a command

- Capitals are the short form: `CH1:SCAle` can be sent as `CH1:SCA`.
- Fill in the parts in braces: `CH{ch}` becomes `CH1`.

## Models that have not been tried

The same commands should work on every model in a series, but only the models under *Tried on* are confirmed. Options, number of channels, ranges and firmware can all make a difference, so run `check` on yours first.

## Found a mistake, or want to add an instrument?

See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT license. Not affiliated with any instrument maker. The manuals are not included; get them from the maker's website.
