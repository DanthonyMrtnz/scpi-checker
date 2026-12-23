---
name: Siglent SDS1000X-E, four-channel models
maker: Siglent
family: SDS1000X-E
models: SDS1104X-E, SDS1204X-E
verified_on: SDS1104X-E
firmware: 8.1.6.1.37R17
date: 2026-11-16
status: verified
manual: Digital Oscilloscopes Programming Guide
manual_number: EN02E
commands: 54
---

# Siglent SDS1000X-E, four-channel models

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| SDS1104X-E | 8.1.6.1.37R17 | 2026-11-16 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Firmware differences

Seen on one SDS1104X-E before and after its update.

| Command or behavior | 6.1.35R2 | 6.1.37R17 |
|---|---|---|
| `:ACQuire:CSWeep`, `:FORMat:DATA`, `:TIMebase:DELay` | refused | accepted (the manual gives them from 6.1.36R6) |
| `SANU?` | refused on its own; `SANU? C1` answers | answers on its own |
| `C{ch}:TRLV {v}` with a level between steps | cut toward zero | rounded |
| Measurement values | 3 significant digits | more digits |
| Sign of the horizontal delay |  | reversed from 6.1.37R2, according to Siglent's release notes; not checked here |

## Commands

Pages are from the Digital Oscilloscopes Programming Guide, EN02E. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `BWL C{ch},{bw}` | `BWL?` | channel bandwidth limit | 43 |
| `C{ch}:ATTN {atten}` | `C{ch}:ATTN?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 42 |
| `C{ch}:CPL {mode}` | `C{ch}:CPL?` | channel input coupling (DC / AC; ground or DC reject on some scopes) | 44 |
| `C{ch}:INVS {state}` | `C{ch}:INVS?` | channel waveform inverted (on / off) | 50 |
| `C{ch}:OFST {v}` | `C{ch}:OFST?` | channel vertical offset (volts) | 45 |
| `C{ch}:SKEW {t}` | `C{ch}:SKEW?` | channel deskew: time the channel's waveform is shifted (seconds) | 46 |
| `C{ch}:TRA OFF` |  | channel shown on screen (on / off) | 47 |
| `C{ch}:TRA ON` | `C{ch}:TRA?` | channel shown on screen (on / off) | 47 |
| `C{ch}:UNIT {units}` | `C{ch}:UNIT?` | channel unit (volts, amps, …) | 48 |
| `C{ch}:VDIV {v}` | `C{ch}:VDIV?` | channel vertical scale (volts per division) | 49 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `MSIZ {n}` | `MSIZ?` | record length (memory depth, points) | 33 |
|  | `SANU?` | record length (memory depth, points) | 36 |
|  | `SARA?` | sample rate (samples per second) | 35 |
| `TDIV {s}` | `TDIV?` | horizontal scale (seconds per division) | 173 |
| `TRDL {t}` | `TRDL?` | horizontal delay from the trigger (seconds) | 174 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CYMT?` | frequency counter's reading of the trigger signal (hertz) | 109 |
|  | `CYMT_HW?` | frequency counter's reading of the trigger signal, full precision | 111 |
| `C{ch}:TRCP {mode}` | `C{ch}:TRCP?` | trigger coupling | 184 |
| `C{ch}:TRLV {v}` | `C{ch}:TRLV?` | trigger level (volts) | 185 |
| `C{ch}:TRSL {slope}` | `C{ch}:TRSL?` | trigger slope (rising / falling) | 194 |
|  | `SAST?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 34 |
| `SET50` |  | set the trigger level to the middle of the signal (50 %) | 183 |
| `TRMD SINGLE` |  | take one acquisition, then stop (single) | 187 |
| `TRMD {mode}` | `TRMD?` | trigger sweep (auto / normal, single on some scopes) | 187 |
| `TRSE EDGE,SR,{src}` | `TRSE?` | edge trigger source | 190 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQW AVERAGE,{n}` |  | acquisition mode: average, and the number of waveforms averaged | 30 |
| `ACQW {mode}` | `ACQW?` | acquisition mode (normal or sample, peak detect, average, …) | 30 |
| `AVGA {n}` | `AVGA?` | waveforms averaged in average mode | 32 |
| `STOP` |  | stop acquiring | 29 |
| `SXSA {state}` | `SXSA?` | sin(x)/x interpolation between samples (on / off) | 37 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `C{ch}:PAVA? {type}` | a measurement's value on the last acquisition | 118 |
| `:FORMat:DATA {mode}` | `:FORMat:DATA?` | digits the scope gives in a measurement reply | 25 |
| `MEACL` |  | remove every measurement from the screen | 125 |
| `PACU FREQ,C{ch}` |  | add a frequency measurement with statistics | 115 |
| `PACU MEAN,C{ch}` |  | add a mean-voltage measurement with statistics | 115 |
| `PACU PKPK,C{ch}` |  | add a peak-to-peak voltage measurement with statistics | 115 |
| `PACU STDEV,C{ch}` |  | add a standard-deviation measurement with statistics | 115 |
| `PACU TIMEL,C{ch}` |  | add a time-at-level measurement (trigger to the edge's crossing) with statistics | 115 |
| `PASTAT RESET` |  | reset the measurement statistics (count back to zero) | 123 |
| `PASTAT {state}` | `PASTAT?` | measurement statistics shown on screen (on / off) | 123 |
|  | `PAVA? CUSTALL` | every measurement slot: what it measures and its value now | 118 |
|  | `PAVA? CUST{m}` | a measurement slot's value on the last acquisition (not its statistics) | 118 |
|  | `PAVA? STAT{m}` | a measurement slot's statistics (current, mean, min, max, std dev, count) | 118 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
| `*CLS` |  | clear the status registers and the error queue | [note](#not-in-the-manual) |
|  | `*ESR?` | event status register; the read clears it (32 = unknown command, 16 = value refused) | [note](#not-in-the-manual) |
|  | `*IDN?` | identity: maker, model, serial, firmware | 21 |
| `*OPC` | `*OPC?` | set the operation-complete bit once the commands before it finish | 22 |
| `*RCL 0` |  | recall the default panel setup | 145 |
| `*RST` |  | reset to the default setup | 22 |
|  | `*STB?` | status byte (4 = the error queue holds an entry) | [note](#not-in-the-manual) |
| `:ACQuire:CSWeep` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 31 |
| `CHDR {state}` | `CHDR?` | command header repeated in a reply (off = the value alone) | 24 |
|  | `INR?` | internal state-change register: new acquisition, trigger ready, … (reading it clears it) | 164 |
|  | `SYST:ERR?` | next entry of the error queue | [note](#not-in-the-manual) |

## Not in the manual

- `*CLS`: Standard IEEE 488.2 command. Confirmed on an SDS1104X-E.
- `*ESR?`: Standard IEEE 488.2 command. Confirmed on an SDS1104X-E.
- `*STB?`: Standard IEEE 488.2 command. Confirmed on an SDS1104X-E.
- `SYST:ERR?`: Standard SCPI command. Confirmed on an SDS1104X-E.
