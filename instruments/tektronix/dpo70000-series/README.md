---
name: Tektronix DPO70000 Series
maker: Tektronix
family: DPO70000
models: DPO70404, DPO70604, DPO70804, DPO71254, DPO71604, DPO72004
verified_on: DPO70404
firmware: 5.3.5 Build 22
date: 2026-12-01
status: verified
manual: MSO/DPO5000, DPO7000, DPO70000, DSA70000, MSO70000 Programmer Manual
manual_number: 077-0010-26
commands: 75
---

# Tektronix DPO70000 Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| DPO70404 | 5.3.5 Build 22 | 2026-12-01 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Commands

Pages are from the MSO/DPO5000, DPO7000, DPO70000, DSA70000, MSO70000 Programmer Manual, 077-0010-26. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-219 |
|  | `CH{ch}:COUPling?` | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-222 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-228 |
| `CH{ch}:POSition {v}` | `CH{ch}:POSition?` | channel vertical position (divisions from the center line) | 2-230 |
|  | `CH{ch}:PRObe:GAIN?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-234 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-246 |
| `CH{ch}:TERmination {z}` | `CH{ch}:TERmination?` | channel input impedance (50 Ω / 1 MΩ) | 2-247 |
| `SELect:CH{ch} OFF` |  | channel shown on screen (on / off) | 2-914 |
| `SELect:CH{ch} ON` | `SELect:CH{ch}?` | channel shown on screen (on / off) | 2-914 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-475 |
| `HORizontal:MODE {mode}` | `HORizontal:MODE?` | horizontal mode (main / XY / roll on some scopes; auto / manual on others, manual = the record length and sample rate are set by command) | 2-479 |
|  | `HORizontal:MODE:RECOrdlength?` | record length (memory depth, points) | 2-480 |
| `HORizontal:MODE:SAMPLERate {rate}` | `HORizontal:MODE:SAMPLERate?` | sample rate (samples per second) | 2-480 |
| `HORizontal:MODE:SCAle {s}` | `HORizontal:MODE:SCAle?` | horizontal scale (seconds per division) | 2-481 |
|  | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-477 |

### Reference clock

| Command | Query | What it does | Page |
|---|---|---|---|
| `ROSc:SOUrce {source}` | `ROSc:SOUrce?` | reference oscillator (internal / external) | 2-662 |
|  | `ROSc:STATE?` | whether the reference oscillator is locked to its source (locked / unlocked) | 2-662 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger:A SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-995 |
| `TRIGger:A:EDGE:COUPling {mode}` | `TRIGger:A:EDGE:COUPling?` | trigger coupling | 2-927 |
| `TRIGger:A:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-928 |
| `TRIGger:A:EDGE:SOUrce {src}` |  | edge trigger source | 2-930 |
| `TRIGger:A:LEVel {v}` |  | trigger level (volts) | 2-931 |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-1138 |
| `TRIGger:A:PULse:CLAss {cls}` |  | kind of pulse trigger (glitch / runt / width and so on) | 2-955 |
| `TRIGger:A:PULse:SOUrce CH{ch}` |  | source of the pulse trigger | 2-968 |
| `TRIGger:A:PULse:WIDth:HIGHLimit {s}` |  | upper width limit (seconds) | 2-981 |
| `TRIGger:A:PULse:WIDth:LOWLimit {s}` |  | lower width limit (seconds) | 2-981 |
| `TRIGger:A:PULse:WIDth:POLarity {polarity}` |  | pulse polarity the width trigger looks for | 2-983 |
| `TRIGger:A:PULse:WIDth:WHEn {when}` |  | width trigger fires inside or outside its limits | 2-985 |
| `TRIGger:A:TYPe {type}` |  | trigger type (edge, pulse, slope, …) | 2-993 |
| `TRIGger:B SETLevel` |  | set the B trigger level to 50 percent of the signal | 2-1177 |
| `TRIGger:B:BY {by}` |  | B trigger waits for a time or for a number of events | 2-1177 |
| `TRIGger:B:EDGE:SLOpe {slope}` |  | B trigger edge (rising / falling) | 2-928 |
| `TRIGger:B:EDGE:SOUrce {src}` |  | B trigger source | 2-930 |
| `TRIGger:B:LEVel {v}` |  | B trigger level (volts) | 2-931 |
| `TRIGger:B:STATE {state}` |  | B trigger (on / off) | 2-1201 |
| `TRIGger:B:TIMe {s}` |  | B trigger delay time (seconds) | 2-1201 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-1207 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-125 |
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-127 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-128 |
| `ACQuire:SAMPlingmode {mode}` |  | sampling mode (real time / equivalent time / interpolated) | 2-130 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-131 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-132 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-294 |
|  | `WFMOutpre:NR_Pt?` | number of points in the waveform data sent | 2-1237 |
|  | `WFMOutpre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-1242 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:GATing {mode}` |  | part of the waveform measured (off = the whole record, the screen, between cursors) | 2-600 |
|  | `MEASUrement:MEAS{m}:COUNt?` | acquisitions a measurement's statistics hold | 2-618 |
|  | `MEASUrement:MEAS{m}:MAXimum?` | a measurement's maximum over its statistics | 2-620 |
|  | `MEASUrement:MEAS{m}:MEAN?` | a measurement's mean over its statistics | 2-620 |
|  | `MEASUrement:MEAS{m}:MINImum?` | a measurement's minimum over its statistics | 2-621 |
| `MEASUrement:MEAS{m}:SOUrce1 CH{ch}` |  | channel a measurement slot is taken on | 2-627 |
| `MEASUrement:MEAS{m}:STATE {state}` |  | measurement slot shown on screen (on / off) | 2-629 |
|  | `MEASUrement:MEAS{m}:STDdev?` | a measurement's standard deviation over its statistics | 2-629 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-630 |
| `MEASUrement:METHod {method}` |  | how the high and low reference levels are found | 2-635 |
| `MEASUrement:STATIstics:COUNt RESET` |  | reset the measurement statistics (count back to zero) | 2-643 |
| `MEASUrement:STATIstics:MODe {mode}` |  | measurement statistics mode (which statistics the scope keeps or reports) | 2-643 |
| `MEASUrement:STATIstics:WEIghting {n}` | `MEASUrement:STATIstics:WEIghting?` | acquisitions the measurement statistics weigh or hold (weighting / count limit) | 2-644 |

### Aux output

| Command | Query | What it does | Page |
|---|---|---|---|
| `AUXout:SOUrce {source}` | `AUXout:SOUrce?` | what the rear-panel Aux Out sends (the A trigger, the reference oscillator on some scopes, a scope event or the AFG's sync pulse) | 2-154 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*CAL?` | start the internal self calibration | 2-212 |
| `*CLS` |  | clear the status registers and the error queue | 2-250 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-484 |
|  | `*OPT?` | installed options (their codes) | 2-649 |
| `*RST` |  | reset to the default setup | 2-664 |
|  | `*STB?` | status byte | 2-920 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-1208 |
|  | `ALLEv?` | next entry of the error queue (0 = no error) | 2-136 |
|  | `CALibrate:RESults:SPC?` | self calibration still running? (asked until the scope answers done) | 2-217 |
|  | `DIAg:RESults?` | internal diagnostics result (pass / fail / not run) | 2-309 |
| `DIAg:SELect:ALL ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-310 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-313 |
| `FACtory` |  | reset to the default setup | 2-430 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-445 |
