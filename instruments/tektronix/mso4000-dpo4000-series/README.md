---
name: Tektronix MSO4000 / DPO4000 Series
maker: Tektronix
family: MSO4000 / DPO4000
models: DPO4032, DPO4034, DPO4054, DPO4104, MSO4032, MSO4034, MSO4054, MSO4104
verified_on: DPO4104
firmware: 2.48, 2.68
date: 2026-11-16
status: verified
manual: MSO4000 and DPO4000 Series Programmer Manual
manual_number: 077-0248-01
commands: 74
---

# Tektronix MSO4000 / DPO4000 Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| DPO4104 | 2.48 | 2026-11-13 | LAN |
| DPO4104 | 2.68 | 2026-11-16 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Firmware differences

Seen on one DPO4104 before and after its update. The update also restored factory settings and cleared the LAN settings.

| Command or behavior | 2.48 | 2.68 |
|---|---|---|
| `MEASUrement:STATIstics:MODE ON` (the form in the manual) | refused; `ALL` is accepted | accepted, reads back `ALL` |
| `ROSc:SOUrce?` | refused | answers |
| `CALibrate:TEMPerature?` | answers | refused |
| `DIAg:RESUlt:FLAg?` after `DIAg:SELect ALL`, before the test is started | `NOT RUN` | `PASS`, so a PASS does not prove the test ran |

## Commands

Pages are from the MSO4000 and DPO4000 Series Programmer Manual, 077-0248-01. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-123 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-124 |
| `CH{ch}:INVert {state}` | `CH{ch}:INVert?` | channel waveform inverted (on / off) | 2-125 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-126 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-127 |
| `CH{ch}:PRObe:GAIN {atten}` | `CH{ch}:PRObe:GAIN?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-130 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-134 |
| `CH{ch}:TERmination {z}` | `CH{ch}:TERmination?` | channel input impedance (50 Ω / 1 MΩ) | 2-135 |
| `SELect:CH{ch} OFF` |  | channel shown on screen (on / off) | 2-405 |
| `SELect:CH{ch} ON` | `SELect:CH{ch}?` | channel shown on screen (on / off) | 2-405 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:MODe {mode}` | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-198 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-198 |
| `HORizontal:POSition {v}` | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-200 |
| `HORizontal:RECOrdlength {n}` | `HORizontal:RECOrdlength?` | record length (memory depth, points) | 2-200 |
|  | `HORizontal:SAMPLERate?` | sample rate (samples per second) | 2-201 |
| `HORizontal:SCAle {s}` | `HORizontal:SCAle?` | horizontal scale (seconds per division) | 2-201 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger FORCe` |  | force one trigger now, without waiting for a trigger event | 2-413 |
| `TRIGger:A SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-414 |
| `TRIGger:A:EDGE:COUPling {mode}` | `TRIGger:A:EDGE:COUPling?` | trigger coupling | 2-456 |
| `TRIGger:A:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-456 |
| `TRIGger:A:EDGE:SOUrce {src}` |  | edge trigger source | 2-457 |
| `TRIGger:A:LEVel {v}` |  | trigger level (volts) | 2-458 |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-470 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-503 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-72 |
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-73 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-73 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-74 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-75 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-149 |
| `DATa:ENCdg ASCIi` |  | format the waveform data is sent in (ASCII / binary) | 2-152 |
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-153 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-154 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-155 |
| `DATa:WIDth {width}` |  | bytes per waveform point (1 / 2) | [note](#not-in-the-manual) |
| `WFMOutpre:BYT_Nr {n}` | `WFMOutpre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-520 |
|  | `WFMOutpre:NR_Pt?` | number of points in the waveform data sent | 2-522 |
|  | `WFMOutpre:XINcr?` | time between waveform data points (seconds) | 2-525 |
|  | `WFMOutpre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-525 |
|  | `WFMOutpre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-526 |
|  | `WFMOutpre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-526 |
|  | `WFMOutpre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-527 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:GATing {mode}` |  | part of the waveform measured (off = the whole record, the screen, between cursors) | 2-217 |
| `MEASUrement:IMMed:SOUrce1 CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-219 |
| `MEASUrement:IMMed:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-220 |
|  | `MEASUrement:IMMed:VALue?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-225 |
|  | `MEASUrement:MEAS{m}:COUNt?` | acquisitions a measurement's statistics hold | 2-228 |
|  | `MEASUrement:MEAS{m}:MAXimum?` | a measurement's maximum over its statistics | 2-230 |
|  | `MEASUrement:MEAS{m}:MEAN?` | a measurement's mean over its statistics | 2-231 |
|  | `MEASUrement:MEAS{m}:MINImum?` | a measurement's minimum over its statistics | 2-231 |
| `MEASUrement:MEAS{m}:SOUrce1 CH{ch}` |  | channel a measurement slot is taken on | 2-231 |
| `MEASUrement:MEAS{m}:STATE {state}` |  | measurement slot shown on screen (on / off) | 2-232 |
|  | `MEASUrement:MEAS{m}:STDdev?` | a measurement's standard deviation over its statistics | 2-233 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-233 |
|  | `MEASUrement:MEAS{m}:VALue?` | a measurement slot's value on the last acquisition (not its statistics) | 2-238 |
| `MEASUrement:STATIstics RESET` |  | reset the measurement statistics (count back to zero) | 2-247 |
| `MEASUrement:STATIstics:MODE {mode}` | `MEASUrement:STATIstics:MODE?` | measurement statistics mode (which statistics the scope keeps or reports) | 2-247 |
| `MEASUrement:STATIstics:WEIghting {n}` | `MEASUrement:STATIstics:WEIghting?` | acquisitions the measurement statistics weigh or hold (weighting / count limit) | 2-248 |

### Front panel

| Command | Query | What it does | Page |
|---|---|---|---|
| `FPAnel:PRESS {button}` |  | press a front-panel button (named in the command) | 2-183 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*CAL?` | start the internal self calibration | 2-119 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-202 |
|  | `*OPT?` | installed options (answers UNKNOWN on this series) | [note](#not-in-the-manual) |
| `*RST` |  | reset to the default setup | 2-334 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-504 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-79 |
|  | `BUSY?` | scope still busy with an operation? (1 = busy, 0 = done) | 2-118 |
| `DIAg:LOOP:OPTion ONCE` |  | run the internal diagnostics once, not in a loop | 2-158 |
|  | `DIAg:RESUlt:FLAg?` | internal diagnostics result (pass / fail / not run) | 2-160 |
|  | `DIAg:RESUlt:LOG?` | internal diagnostics log: each test and its result | 2-160 |
| `DIAg:SELect ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-161 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-162 |
| `FACtory` |  | reset to the default setup | 2-176 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-190 |
| `VERBose {state}` |  | keywords in a reply in full or short form (on = full, off = short) | 2-507 |

## Not in the manual

- `DATa:WIDth {width}`: 1 and 2 accepted, and WFMOutpre:BYT_Nr? follows.
- `*OPT?`: Standard IEEE 488.2 command. Accepted on two firmware versions.
