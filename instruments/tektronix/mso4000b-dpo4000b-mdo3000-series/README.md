---
name: Tektronix MSO4000B / DPO4000B and MDO3000 Series
maker: Tektronix
family: MSO4000B / DPO4000B / MDO3000
models: DPO4102B, DPO4104B, MSO4102B, MSO4104B, MDO3104, MDO3014
verified_on: MSO4104B, MDO3104
firmware: 3.22, 1.30
date: 2026-12-04
status: verified
manual: MDO4000/B/C, MSO/DPO4000B and MDO3000 Programmer Manual
manual_number: 077-0510-09
commands: 119
---

# Tektronix MSO4000B / DPO4000B and MDO3000 Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| MSO4104B | 3.22 | 2026-04-27 | not recorded |
| MDO3104 | 1.30 | 2026-12-04 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- Some commands need something not every instrument has: the digital voltmeter (`DVM`), the spectrum analyzer on MDO models (`SA`), the built-in generator (`AFG`), digital channels (`MSO`). They are marked in the tables, and the script leaves out the ones yours does not have.

## Commands

Pages are from the MDO4000/B/C, MSO/DPO4000B and MDO3000 Programmer Manual, 077-0510-09. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-221 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-221 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-223 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-224 |
| `CH{ch}:PRObe:GAIN {atten}` |  | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-229 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-233 |
| `CH{ch}:TERmination {z}` | `CH{ch}:TERmination?` | channel input impedance (50 Ω / 1 MΩ) | 2-234 |
| `SELect:CH{ch} OFF` |  | channel shown on screen (on / off) | 2-755 |
| `SELect:CH{ch} ON` | `SELect:CH{ch}?` | channel shown on screen (on / off) | 2-755 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:MODe {mode}` | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-345 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-345 |
| `HORizontal:POSition {v}` | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-347 |
| `HORizontal:RECOrdlength {n}` | `HORizontal:RECOrdlength?` | record length (memory depth, points) | 2-348 |
|  | `HORizontal:SAMPLERate?` | sample rate (samples per second) | 2-348 |
| `HORizontal:SCAle {s}` | `HORizontal:SCAle?` | horizontal scale (seconds per division) | 2-349 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger FORCe` |  | force one trigger now, without waiting for a trigger event | 2-769 |
| `TRIGger:A SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-770 |
| `TRIGger:A:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-875 |
| `TRIGger:A:EDGE:SOUrce {src}` |  | edge trigger source | 2-876 |
| `TRIGger:A:LEVel {v}` | `TRIGger:A:LEVel?` | trigger level of the channel the trigger is set to (volts) | [note](#not-in-the-manual) |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-890 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-930 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-114 |
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-115 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-115 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-116 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-117 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-270 |
| `DATa:ENCdg ASCII` |  | format the waveform data is sent in (ASCII / binary) | 2-275 |
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-277 |
| `DATa:SOUrce D{d}` |  | digital channel the next waveform-data read is taken from | 2-277 |
| `DATa:SOUrce {trace}` |  | spectrum trace the next waveform-data read is taken from (Normal / Average / Max Hold / Min Hold; sent as linear watts) | 2-277 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-278 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-279 |
| `DATa:WIDth {width}` |  | bytes per waveform data point (1 / 2) | 2-280 |
| `WFMOutpre:BYT_Nr {n}` | `WFMOutpre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-962 |
|  | `WFMOutpre:NR_Pt?` | number of points in the waveform data sent | 2-965 |
|  | `WFMOutpre:XINcr?` | time between waveform data points (seconds) | 2-970 |
|  | `WFMOutpre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-971 |
|  | `WFMOutpre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-972 |
|  | `WFMOutpre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-972 |
|  | `WFMOutpre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-973 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:GATing {mode}` |  | part of the waveform measured (off = the whole record, the screen, between cursors) | 2-421 |
| `MEASUrement:IMMed:SOUrce1 CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-424 |
| `MEASUrement:IMMed:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-424 |
|  | `MEASUrement:IMMed:VALue?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-430 |
|  | `MEASUrement:MEAS{m}:COUNt?` | acquisitions a measurement's statistics hold | 2-433 |
|  | `MEASUrement:MEAS{m}:MEAN?` | a measurement's mean over its statistics | 2-436 |
| `MEASUrement:MEAS{m}:SOUrce1 CH{ch}` |  | channel a measurement slot is taken on | 2-436 |
| `MEASUrement:MEAS{m}:STATE {state}` |  | measurement slot shown on screen (on / off) | 2-437 |
|  | `MEASUrement:MEAS{m}:STDdev?` | a measurement's standard deviation over its statistics | 2-438 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-438 |
|  | `MEASUrement:MEAS{m}:VALue?` | a measurement slot's value on the last acquisition (not its statistics) | 2-444 |
| `MEASUrement:STATIstics RESET` |  | reset the measurement statistics (count back to zero) | 2-450 |
| `MEASUrement:STATIstics:MODe {mode}` |  | measurement statistics mode (which statistics the scope keeps or reports) | 2-451 |
| `MEASUrement:STATIstics:WEIghting {n}` |  | acquisitions the measurement statistics weigh or hold (weighting / count limit) | 2-451 |

### Digital voltmeter

| Command | Query | What it does | Page |
|---|---|---|---|
| `DVM:AUTORange {state}` |  | digital voltmeter auto range (on / off) *(needs DVM)* | 2-296 |
|  | `DVM:MEASUrement:FREQuency?` | the digital voltmeter's frequency reading of its channel (hertz) *(needs DVM)* | 2-297 |
|  | `DVM:MEASUrement:VALue?` | the digital voltmeter's reading (the large number at the top of its readout) *(needs DVM)* | 2-300 |
| `DVM:MODe {mode}` | `DVM:MODe?` | digital voltmeter mode (DC, AC RMS, AC+DC RMS, frequency on some scopes, off = removed) *(needs DVM)* | 2-300 |
| `DVM:SOUrce CH{ch}` | `DVM:SOUrce?` | channel the digital voltmeter reads *(needs DVM)* | 2-301 |

### Spectrum analyzer

| Command | Query | What it does | Page |
|---|---|---|---|
| `MARKER:MANual {state}` |  | spectrum manual markers a and b shown (on / off) *(needs SA)* | 2-358 |
|  | `MARKER:M{m}:AMPLitude:ABSolute?` | amplitude at a spectrum manual marker (in the spectrum's unit, dBm) *(needs SA)* | 2-359 |
| `MARKER:M{m}:FREQuency:ABSolute {hz}` | `MARKER:M{m}:FREQuency:ABSolute?` | frequency a spectrum manual marker sits at (hertz, inside start to stop) *(needs SA)* | 2-360 |
|  | `MARKER:M{m}:NOISEDensity?` | noise density at a spectrum manual marker, read on the Normal trace (dBm/Hz) *(needs SA)* | 2-362 |
| `MARKER:PEAK:EXCURsion {db}` |  | how far a spectrum peak must rise above its surroundings to get an automatic marker (dB) *(needs SA)* | 2-363 |
| `MARKER:PEAK:MAXimum {n}` |  | most automatic peak markers the spectrum shows *(needs SA)* | 2-363 |
| `MARKER:PEAK:STATE {state}` |  | spectrum automatic peak markers shown (on / off) *(needs SA)* | 2-364 |
| `MARKER:PEAK:THReshold {dbm}` |  | lowest amplitude a spectrum peak needs to get an automatic marker (dBm) *(needs SA)* | 2-365 |
| `MARKER:REFERence CENTER` |  | move the spectrum's center frequency to the Reference marker's frequency *(needs SA)* | 2-365 |
|  | `MARKER:REFERence:AMPlitude?` | amplitude of the spectrum's Reference marker (the highest automatic peak marker, dBm) *(needs SA)* | 2-366 |
|  | `MARKER:REFERence:FREQuency?` | frequency of the spectrum's Reference marker (the highest automatic peak marker) *(needs SA)* | 2-366 |
| `RF:DETECTionmethod:MODe {mode}` | `RF:DETECTionmethod:MODe?` | spectrum detection method chosen automatically or by command (auto / manual) *(needs SA)* | 2-546 |
| `RF:DETECTionmethod:RF_AVErage {method}` | `RF:DETECTionmethod:RF_AVErage?` | how the Average trace reduces each screen point's interval to one value (+peak / −peak / sample / average; set in manual detection only) *(needs SA)* | 2-546 |
| `RF:FREQuency {hz}` | `RF:FREQuency?` | spectrum center frequency (hertz) *(needs SA)* | 2-550 |
|  | `RF:PRObe:ID:TYPe?` | type of the probe or preamplifier on the RF input *(needs SA)* | 2-568 |
| `RF:PRObe:PREAmp:MODe {mode}` | `RF:PRObe:PREAmp:MODe?` | RF input preamplifier mode set (auto = amplify below a −15 dBm reference level / bypass) *(needs SA)* | 2-569 |
|  | `RF:PRObe:PREAmp:STATus?` | what the RF input preamplifier is doing now (none attached / on / bypassed) *(needs SA)* | 2-570 |
| `RF:RBW {hz}` | `RF:RBW?` | resolution bandwidth (hertz; taken in manual mode only) *(needs SA)* | 2-572 |
| `RF:RBW:MODe {mode}` | `RF:RBW:MODe?` | resolution bandwidth set from the span (auto) or by command (manual) *(needs SA)* | 2-572 |
| `RF:REFLevel {dbm}` | `RF:REFLevel?` | spectrum reference level (the amplitude at the top of the screen, dBm) *(needs SA)* | 2-573 |
|  | `RF:RF_AVErage:COUNt?` | spectrum acquisitions the Average trace holds so far *(needs SA)* | 2-575 |
|  | `RF:RF_AVErage:NUMAVg?` | spectrum acquisitions the Average trace averages (2 to 512, powers of 2) *(needs SA)* | 2-575 |
| `RF:SPAN {hz}` | `RF:SPAN?` | spectrum span (stop minus start frequency, hertz) *(needs SA)* | 2-581 |
| `RF:SPECTRUMTrace RESET` |  | restart the spectrum Average, Max Hold and Min Hold traces *(needs SA)* | 2-587 |
| `RF:STARt {hz}` | `RF:STARt?` | spectrum start frequency (left edge of the screen, hertz) *(needs SA)* | 2-588 |
| `RF:STOP {hz}` | `RF:STOP?` | spectrum stop frequency (right edge of the screen, hertz) *(needs SA)* | 2-589 |
|  | `SEARCH:SPECTral:LIST?` | list of the spectrum's automatic peak markers (frequency and amplitude of each) *(needs SA)* | 2-753 |
| `SELect:RF_AVErage {state}` |  | spectrum Average trace shown (on / off; the average of several acquisitions at each point) *(needs SA)* | 2-759 |
| `SELect:RF_NORMal {state}` |  | spectrum Normal trace shown (on / off) *(needs SA)* | 2-761 |

### Built-in generator

| Command | Query | What it does | Page |
|---|---|---|---|
| `AFG:AMPLitude {amp}` |  | the scope's built-in generator: amplitude (volts peak-to-peak, into the load set) *(needs AFG)* | 2-124 |
| `AFG:FREQuency {freq}` |  | the scope's built-in generator: frequency (hertz) *(needs AFG)* | 2-130 |
| `AFG:FUNCtion {func}` |  | the scope's built-in generator: waveform shape (sine, square, DC, …) *(needs AFG)* | 2-131 |
| `AFG:OFFSet {v}` |  | the scope's built-in generator: DC offset (volts) *(needs AFG)* | 2-138 |
| `AFG:OUTPut:LOAd:IMPEDance {load}` |  | the scope's built-in generator: the load its amplitude is set for (50 Ω / high impedance) *(needs AFG)* | 2-139 |
| `AFG:OUTPut:STATE {state}` |  | the scope's built-in generator: output (on / off) *(needs AFG)* | 2-139 |

### Digital channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `D{d}:THReshold {v}` | `D{d}:THReshold?` | digital channel logic threshold (volts, or a TTL / ECL preset) *(needs MSO)* | 2-303 |
| `SELect:D{d} {state}` |  | digital channel shown on screen (on / off) *(needs MSO)* | 2-757 |

### Aux output

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `AUXOut:SOUrce?` | what the rear-panel Aux Out sends (the A trigger, the reference oscillator on some scopes, a scope event or the AFG's sync pulse) | 2-156 |

### Front panel

| Command | Query | What it does | Page |
|---|---|---|---|
| `FPAnel:PRESS {button}` |  | press a front-panel button (named in the command) | 2-328 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*CAL?` | start the internal self calibration | 2-209 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-350 |
|  | `*OPT?` | installed options (their codes) | 2-458 |
| `*RST` |  | reset to the default setup | 2-592 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-931 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-149 |
|  | `BUSY?` | scope still busy with an operation? (1 = busy, 0 = done) | 2-209 |
| `CALibrate:INTERNal` |  | start the signal path compensation | 2-212 |
|  | `CALibrate:INTERNal:STATus?` | internal self calibration result (not run / pass / fail / running) | 2-213 |
|  | `CALibrate:RESults:SPC?` | result of the last signal path compensation (pass / fail / not run) | 2-217 |
|  | `CONFIGuration:ANALOg:NUMCHANnels?` | number of analog channels the unit has | 2-239 |
| `DIAg:LOOP:OPTion ONCE` |  | run the internal diagnostics once, not in a loop | 2-284 |
|  | `DIAg:RESUlt:FLAg?` | internal diagnostics result (pass / fail / not run) | 2-285 |
|  | `DIAg:RESUlt:LOG?` | internal diagnostics log: each test and its result | 2-286 |
| `DIAg:SELect ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-286 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-288 |
| `FACtory` |  | reset to the default setup | 2-317 |
| `HEADer {state}` | `HEADer?` | command header repeated in a reply (off = the value alone) | 2-337 |
| `REBOOT` |  | restart the scope, as a press of the power button (it powers back on after about 5 s) | 2-538 |

## Not in the manual

- `TRIGger:A:LEVel {v}`: The manual gives only the TRIGger:A:LEVel:CH<x> form. The short form was accepted and read back on an MDO3104.
