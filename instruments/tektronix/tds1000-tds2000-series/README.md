---
name: Tektronix TDS1000 / TDS2000 and B Series
maker: Tektronix
family: TDS1000 / TDS2000 / TDS1000B / TDS2000B
models: TDS2022B, TDS2024, TDS2024B
verified_on: TDS2024B
firmware: 22.01
date: 2026-04-08
status: partly-verified
manual: TDS200, TDS1000/2000, TDS1000B/2000B, TPS2000 Programmer Manual
manual_number: 071-1075-04
commands: 40
---

# Tektronix TDS1000 / TDS2000 and B Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| TDS2024B | 22.01 | 2026-04-08 | not recorded |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- A few commands were checked for format only, not sent.
- Tektronix has since replaced this manual with 077-0444-03.

## Commands

Pages are from the TDS200, TDS1000/2000, TDS1000B/2000B, TPS2000 Programmer Manual, 071-1075-04. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-63 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-64 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-67 |
| `CH{ch}:PRObe {atten}` |  | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-68 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-69 |
| `SELect:CH{ch} ON` |  | channel shown on screen (on / off) | 2-197 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:MAIn:POSition {v}` | `HORizontal:MAIn:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-137 |
| `HORizontal:MAIn:SCAle {s}` | `HORizontal:MAIn:SCAle?` | horizontal scale (seconds per division) | 2-138 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger:MAIn SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-222 |
| `TRIGger:MAIn:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-224 |
| `TRIGger:MAIn:EDGE:SOUrce {src}` |  | edge trigger source | 2-225 |
| `TRIGger:MAIn:LEVel {v}` |  | trigger level (volts) | 2-228 |
| `TRIGger:MAIn:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-228 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-239 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-46 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-48 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-49 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-84 |
| `DATa:ENCdg ASCII` |  | format the waveform data is sent in (ASCII / binary) | 2-87 |
| `DATa:SOUrce CH{ch}` |  | waveform the next waveform-data read is taken from | 2-89 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-90 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-91 |
| `DATa:WIDth {w}` |  | bytes per waveform data point (1 / 2) | 2-92 |
| `WFMPre:BYT_Nr {n}` | `WFMPre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-246 |
|  | `WFMPre:NR_Pt?` | number of points in the waveform data sent | 2-248 |
|  | `WFMPre:XINcr?` | time between waveform data points (seconds) | 2-252 |
|  | `WFMPre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-254 |
|  | `WFMPre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-255 |
|  | `WFMPre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-256 |
|  | `WFMPre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-258 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:IMMed:SOUrce1 CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-157 |
| `MEASUrement:IMMed:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-158 |
|  | `MEASUrement:IMMed:VALue?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-162 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-143 |
|  | `*OPT?` | installed options | [note](#not-in-the-manual) |
| `*RST` |  | reset to the default setup | 2-190 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-240 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-55 |
|  | `BUSY?` | self calibration still running? (asked until the scope answers done) | 2-57 |
| `CALibrate:INTERNAL` |  | start the internal self calibration | 2-61 |

## Not in the manual

- `*OPT?`: Standard IEEE 488.2 command. Not confirmed: no record of what the scope answers.
