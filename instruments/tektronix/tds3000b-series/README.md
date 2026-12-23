---
name: Tektronix TDS3000B Series
maker: Tektronix
family: TDS3000B
models: TDS3012B, TDS3014B, TDS3032B, TDS3034B, TDS3052B, TDS3054B
verified_on: TDS3054B, TDS3034B
firmware: 3.35, 3.41
date: 2026-11-20
status: verified
manual: TDS3000, TDS3000B and TDS3000C Series Programmer Manual
manual_number: 071-0381-03
commands: 75
---

# Tektronix TDS3000B Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| TDS3054B | 3.35 | 2026-10-27 | LAN |
| TDS3034B | 3.41 | 2026-11-20 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- The measurement statistics commands need the TDS3AAM module and were confirmed on the TDS3054B only.
- Some commands need something not every instrument has: the advanced analysis module (`TDS3AAM`). They are marked in the tables, and the script leaves out the ones yours does not have.

## Commands

Pages are from the TDS3000, TDS3000B and TDS3000C Series Programmer Manual, 071-0381-03. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-63 |
| `CH{ch}:COUPling {mode}` | `CH{ch}:COUPling?` | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-64 |
| `CH{ch}:IMPedance {z}` | `CH{ch}:IMPedance?` | channel input impedance (50 Ω / 1 MΩ) | 2-66 |
| `CH{ch}:INVert {state}` | `CH{ch}:INVert?` | channel waveform inverted (on / off) | 2-66 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-67 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-68 |
| `CH{ch}:PRObe {atten}` | `CH{ch}:PRObe?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-68 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-69 |
| `SELect:CH{ch} OFF` |  | channel shown on screen (on / off) | 2-260 |
| `SELect:CH{ch} ON` | `SELect:CH{ch}?` | channel shown on screen (on / off) | 2-260 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:STATE {mode}` | `HORizontal:DELay:STATE?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-144 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-145 |
| `HORizontal:MAIn:SCAle {s}` | `HORizontal:MAIn:SCAle?` | horizontal scale (seconds per division) | 2-146 |
| `HORizontal:RECORDLength {n}` | `HORizontal:RECORDLength?` | record length (memory depth, points) | 2-147 |
| `HORizontal:TRIGger:POSition {v}` | `HORizontal:TRIGger:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-148 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger FORCe` |  | force one trigger now, without waiting for a trigger event | 2-265 |
| `TRIGger:A:EDGe:COUPling {mode}` | `TRIGger:A:EDGe:COUPling?` | trigger coupling | 2-268 |
| `TRIGger:A:EDGe:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-269 |
| `TRIGger:A:EDGe:SOUrce {src}` |  | edge trigger source | 2-269 |
| `TRIGger:A:LEVel {v}` |  | trigger level (volts) | 2-271 |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-277 |
| `TRIGger:A:SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-289 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-306 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-45 |
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-46 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-47 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-48 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-49 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-90 |
| `DATa:ENCdg ASCIi` |  | format the waveform data is sent in (ASCII / binary) | 2-93 |
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-94 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-95 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-96 |
| `DATa:WIDth {width}` |  | bytes per waveform data point (1 / 2) | 2-97 |
| `WFMPre:BYT_Nr {n}` | `WFMPre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-316 |
|  | `WFMPre:NR_Pt?` | number of points in the waveform data sent | 2-318 |
|  | `WFMPre:XINcr?` | time between waveform data points (seconds) | 2-320 |
|  | `WFMPre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-322 |
|  | `WFMPre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-322 |
|  | `WFMPre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-323 |
|  | `WFMPre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-325 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:GATing {mode}` |  | part of the waveform measured (off = the whole record, the screen, between cursors) | 2-207 |
| `MEASUrement:IMMed:SOUrce1 CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-210 |
| `MEASUrement:IMMed:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-211 |
|  | `MEASUrement:IMMed:VALue?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-213 |
|  | `MEASUrement:MEAS{m}:COUNt?` | acquisitions a measurement's statistics hold *(needs TDS3AAM)* | 2-216 |
|  | `MEASUrement:MEAS{m}:DATa?` | a measurement slot's displayed value and its error qualifier (0 = good) | 2-217 |
|  | `MEASUrement:MEAS{m}:MAXimum?` | a measurement's maximum over its statistics *(needs TDS3AAM)* | 2-220 |
|  | `MEASUrement:MEAS{m}:MEAN?` | a measurement's mean over its statistics *(needs TDS3AAM)* | 2-220 |
|  | `MEASUrement:MEAS{m}:MINImum?` | a measurement's minimum over its statistics *(needs TDS3AAM)* | 2-221 |
| `MEASUrement:MEAS{m}:SOUrce1 CH{ch}` |  | channel a measurement slot is taken on | 2-221 |
| `MEASUrement:MEAS{m}:STATE {state}` |  | measurement slot shown on screen (on / off) | 2-222 |
|  | `MEASUrement:MEAS{m}:STDdev?` | a measurement's standard deviation over its statistics *(needs TDS3AAM)* | 2-223 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-223 |
|  | `MEASUrement:MEAS{m}:VALue?` | a measurement slot's value on the last acquisition (not its statistics) | 2-226 |
| `MEASUrement:STATIstics:MODE OFF;MODE MEANSTDdev` |  | reset the measurement statistics (count back to zero) *(needs TDS3AAM)* | 2-232 |
| `MEASUrement:STATIstics:MODE {mode}` | `MEASUrement:STATIstics:MODE?` | measurement statistics mode (which statistics the scope keeps or reports) *(needs TDS3AAM)* | 2-232 |
| `MEASUrement:STATIstics:WEIghting {n}` | `MEASUrement:STATIstics:WEIghting?` | acquisitions the measurement statistics weigh or hold (weighting / count limit) *(needs TDS3AAM)* | 2-233 |

### Front panel

| Command | Query | What it does | Page |
|---|---|---|---|
| `FPAnel:PRESS {button}` |  | press a front-panel button (named in the command) | 2-135 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*CAL?` | start the internal self calibration | 2-57 |
|  | `*IDN?` | installed options (their codes) | 2-149 |
| `*RST` |  | reset to the default setup | 2-252 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-307 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-54 |
|  | `BUSY?` | scope still busy with an operation? (1 = busy, 0 = done) | 2-55 |
|  | `CALibrate:INTERNal:STATUS?` | self calibration still running? (asked until the scope answers done) | 2-62 |
| `DIAg:LOOP:OPTion ONCE` |  | run the internal diagnostics once, not in a loop | 2-100 |
|  | `DIAg:RESUlt:FLAg?` | internal diagnostics result (pass / fail / not run) | 2-101 |
|  | `DIAg:RESUlt:LOG?` | internal diagnostics log: each test and its result | 2-101 |
| `DIAg:SELect:ALL ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-14 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-102 |
| `FACtory` |  | reset to the default setup | 2-127 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-143 |
| `RECAll:SETUp FACtory` |  | recall the factory / default setup (the panel's Default Setup key) | 2-247 |
| `VERBose {state}` |  | keywords in a reply in full or short form (on = full, off = short) | 2-308 |
