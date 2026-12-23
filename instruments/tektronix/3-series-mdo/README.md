---
name: Tektronix 3 Series MDO
maker: Tektronix
family: 3 Series MDO
models: MDO32, MDO34
verified_on: MDO34
firmware: 1.12.15, 1.19.13, 1.21.1
date: 2026-12-18
status: verified
manual: 3 Series MDO Programmer Manual
manual_number: 077-1498-06
commands: 119
---

# Tektronix 3 Series MDO

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| MDO34 | 1.12.15 | 2026-09-11 | LAN |
| MDO34 | 1.19.13 | 2026-10-26 | USB |
| MDO34 | 1.21.1 | 2026-12-18 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- The built-in generator, voltmeter and digital channel commands were accepted on firmware 1.12.15 only. The other two scopes do not have those options.
- Some commands need something not every instrument has: the digital voltmeter (`DVM`), the built-in generator (`AFG`), digital channels (`MSO`). They are marked in the tables, and the script leaves out the ones yours does not have.

## Commands

Pages are from the 3 Series MDO Programmer Manual, 077-1498-06. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-199 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-199 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-201 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-202 |
| `CH{ch}:PRObe:GAIN {atten}` |  | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-207 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-211 |
| `CH{ch}:TERmination {z}` | `CH{ch}:TERmination?` | channel input impedance (50 Ω / 1 MΩ) | 2-212 |
| `SELect:CH{ch} OFF` |  | channel shown on screen (on / off) | 2-679 |
| `SELect:CH{ch} ON` |  | channel shown on screen (on / off) | 2-679 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:MODe {mode}` | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-314 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-314 |
| `HORizontal:POSition {v}` | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-316 |
| `HORizontal:RECOrdlength {n}` | `HORizontal:RECOrdlength?` | record length (memory depth, points) | 2-317 |
|  | `HORizontal:SAMPLERate?` | sample rate (samples per second) | 2-318 |
| `HORizontal:SCAle {s}` | `HORizontal:SCAle?` | horizontal scale (seconds per division) | 2-318 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `DISplay:TRIGFrequency {state}` | `DISplay:TRIGFrequency?` | trigger frequency counter readout shown on screen (on / off) | 2-269 |
| `TRIGger FORCe` |  | force one trigger now, without waiting for a trigger event | 2-692 |
| `TRIGger:A SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-692 |
| `TRIGger:A:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-775 |
| `TRIGger:A:EDGE:SOUrce {src}` |  | edge trigger source | 2-776 |
| `TRIGger:A:LEVel:CH{ch} {v}` |  | trigger level (volts) | 2-778 |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-789 |
|  | `TRIGger:FREQuency?` | frequency counter's reading of the trigger signal (hertz) | 2-822 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-822 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-100 |
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-101 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-101 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-103 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-104 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-245 |
| `DATa:ENCdg ASCII` |  | format the waveform data is sent in (ASCII / binary) | 2-250 |
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-252 |
| `DATa:SOUrce D{d}` |  | digital channel the next waveform-data read is taken from | 2-252 |
| `DATa:SOUrce {trace}` |  | spectrum trace the next waveform-data read is taken from (Normal / Average / Max Hold / Min Hold; sent as linear watts) | 2-252 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-253 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-254 |
| `DATa:WIDth {width}` |  | bytes per waveform data point (1 / 2) | 2-255 |
| `WFMOutpre:BYT_Nr {n}` | `WFMOutpre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-852 |
|  | `WFMOutpre:NR_Pt?` | number of points in the waveform data sent | 2-856 |
|  | `WFMOutpre:XINcr?` | time between waveform data points (seconds) | 2-861 |
|  | `WFMOutpre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-862 |
|  | `WFMOutpre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-862 |
|  | `WFMOutpre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-863 |
|  | `WFMOutpre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-864 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:IMMed:SOUrce1 CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-391 |
| `MEASUrement:IMMed:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-391 |
|  | `MEASUrement:IMMed:VALue?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-397 |
|  | `MEASUrement:MEAS{m}:COUNt?` | acquisitions a measurement's statistics hold | 2-400 |
|  | `MEASUrement:MEAS{m}:MAXimum?` | a measurement's maximum over its statistics | 2-402 |
|  | `MEASUrement:MEAS{m}:MEAN?` | a measurement's mean over its statistics | 2-403 |
|  | `MEASUrement:MEAS{m}:MINImum?` | a measurement's minimum over its statistics | 2-403 |
| `MEASUrement:MEAS{m}:SHOWSTATISTICS {state}` | `MEASUrement:MEAS{m}:SHOWSTATISTICS?` | statistics shown in the measurement's badge (on / off) | [note](#not-in-the-manual) |
| `MEASUrement:MEAS{m}:SOUrce1 CH{ch}` |  | channel a measurement slot is taken on | 2-403 |
| `MEASUrement:MEAS{m}:STATE {state}` |  | measurement slot shown on screen (on / off) | 2-404 |
|  | `MEASUrement:MEAS{m}:STDdev?` | a measurement's standard deviation over its statistics | 2-405 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-405 |
|  | `MEASUrement:MEAS{m}:VALue?` | a measurement slot's value on the last acquisition (not its statistics) | 2-411 |
| `MEASUrement:STATIstics RESET` |  | reset the measurement statistics (count back to zero) | 2-417 |
| `MEASUrement:STATIstics:MODe {mode}` | `MEASUrement:STATIstics:MODe?` | measurement statistics mode (which statistics the scope keeps or reports) | 2-418 |
| `MEASUrement:STATIstics:WEIghting {n}` | `MEASUrement:STATIstics:WEIghting?` | acquisitions the measurement statistics weigh or hold (weighting / count limit) | 2-418 |

### Digital voltmeter

| Command | Query | What it does | Page |
|---|---|---|---|
| `DVM:AUTORange {state}` |  | digital voltmeter auto range (on / off) *(needs DVM)* | 2-271 |
|  | `DVM:MEASUrement:FREQuency?` | the digital voltmeter's frequency reading of its channel (hertz) *(needs DVM)* | 2-272 |
|  | `DVM:MEASUrement:VALue?` | the digital voltmeter's reading (the large number at the top of its readout) *(needs DVM)* | 2-275 |
| `DVM:MODe {mode}` | `DVM:MODe?` | digital voltmeter mode (DC, AC RMS, AC+DC RMS, frequency on some scopes, off = removed) *(needs DVM)* | 2-275 |
| `DVM:SOUrce CH{ch}` | `DVM:SOUrce?` | channel the digital voltmeter reads *(needs DVM)* | 2-276 |

### Spectrum analyzer

| Command | Query | What it does | Page |
|---|---|---|---|
| `MARKER:MANual {state}` |  | spectrum manual markers a and b shown (on / off) | 2-328 |
|  | `MARKER:M{m}:AMPLitude:ABSolute?` | amplitude at a spectrum manual marker (in the spectrum's unit, dBm) | 2-329 |
| `MARKER:M{m}:FREQuency:ABSolute {hz}` | `MARKER:M{m}:FREQuency:ABSolute?` | frequency a spectrum manual marker sits at (hertz, inside start to stop) | 2-330 |
|  | `MARKER:M{m}:NOISEDensity?` | noise density at a spectrum manual marker, read on the Normal trace (dBm/Hz) | 2-332 |
|  | `MARKER:REFERence:AMPlitude?` | amplitude of the spectrum's Reference marker (the highest automatic peak marker, dBm) | 2-336 |
|  | `MARKER:REFERence:FREQuency?` | frequency of the spectrum's Reference marker (the highest automatic peak marker) | 2-336 |
| `RF:DETECTionmethod:MODe {mode}` | `RF:DETECTionmethod:MODe?` | spectrum detection method chosen automatically or by command (auto / manual) | 2-509 |
| `RF:DETECTionmethod:RF_AVErage {method}` | `RF:DETECTionmethod:RF_AVErage?` | how the Average trace reduces each screen point's interval to one value (+peak / −peak / sample / average; set in manual detection only) | 2-510 |
| `RF:FREQuency {hz}` | `RF:FREQuency?` | spectrum center frequency (hertz) | 2-514 |
|  | `RF:PRObe:ID:SERnumber?` | serial number of the probe or preamplifier on the RF input | 2-531 |
|  | `RF:PRObe:ID:TYPe?` | type of the probe or preamplifier on the RF input | 2-532 |
| `RF:PRObe:PREAmp:MODe {mode}` | `RF:PRObe:PREAmp:MODe?` | RF input preamplifier mode set (auto = amplify below a −15 dBm reference level / bypass) | 2-532 |
|  | `RF:PRObe:PREAmp:STATus?` | what the RF input preamplifier is doing now (none attached / on / bypassed) | 2-533 |
| `RF:RBW {hz}` | `RF:RBW?` | resolution bandwidth (hertz; taken in manual mode only) | 2-535 |
| `RF:RBW:MODe {mode}` | `RF:RBW:MODe?` | resolution bandwidth set from the span (auto) or by command (manual) | 2-536 |
| `RF:REFLevel {dbm}` | `RF:REFLevel?` | spectrum reference level (the amplitude at the top of the screen, dBm) | 2-536 |
|  | `RF:RF_AVErage:COUNt?` | spectrum acquisitions the Average trace holds so far | 2-538 |
|  | `RF:RF_AVErage:NUMAVg?` | spectrum acquisitions the Average trace averages (2 to 512, powers of 2) | 2-539 |
| `RF:SPAN {hz}` | `RF:SPAN?` | spectrum span (stop minus start frequency, hertz) | 2-540 |
| `RF:SPECTRUMTrace RESET` |  | restart the spectrum Average, Max Hold and Min Hold traces | 2-545 |
| `RF:STARt {hz}` | `RF:STARt?` | spectrum start frequency (left edge of the screen, hertz) | 2-545 |
| `RF:STOP {hz}` | `RF:STOP?` | spectrum stop frequency (right edge of the screen, hertz) | 2-546 |
|  | `RF:UNIts?` | unit of the spectrum's amplitudes (dBm after the default setup) | 2-547 |
| `SELect:RF_AVErage {state}` |  | spectrum Average trace shown (on / off; the average of several acquisitions at each point) | 2-682 |
| `SELect:RF_NORMal {state}` |  | spectrum Normal trace shown (on / off) | 2-684 |

### Built-in generator

| Command | Query | What it does | Page |
|---|---|---|---|
| `AFG:AMPLitude {amp}` |  | the scope's built-in generator: amplitude (volts peak-to-peak, into the load set) *(needs AFG)* | 2-104 |
| `AFG:FREQuency {freq}` |  | the scope's built-in generator: frequency (hertz) *(needs AFG)* | 2-111 |
| `AFG:FUNCtion {func}` |  | the scope's built-in generator: waveform shape (sine, square, DC, …) *(needs AFG)* | 2-112 |
| `AFG:OFFSet {v}` |  | the scope's built-in generator: DC offset (volts) *(needs AFG)* | 2-118 |
| `AFG:OUTPut:LOAd:IMPEDance {load}` |  | the scope's built-in generator: the load its amplitude is set for (50 Ω / high impedance) *(needs AFG)* | 2-119 |
| `AFG:OUTPut:STATE {state}` |  | the scope's built-in generator: output (on / off) *(needs AFG)* | 2-120 |

### Digital channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `D{d}:THReshold {v}` | `D{d}:THReshold?` | digital channel logic threshold (volts, or a TTL / ECL preset) *(needs MSO)* | 2-278 |
| `SELect:D{d} {state}` |  | digital channel shown on screen (on / off) *(needs MSO)* | 2-681 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-319 |
|  | `*OPT?` | installed options (their codes) | 2-429 |
| `*RST` |  | reset to the default setup | 2-550 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-823 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-129 |
|  | `BUSY?` | scope still busy with an operation? (1 = busy, 0 = done) | 2-187 |
| `CALibrate:INTERNal` |  | start the internal self calibration | 2-190 |
|  | `CALibrate:INTERNal:STATus:RF?` | internal self calibration result of the spectrum analyzer section (not run / pass / fail / running) | 2-191 |
|  | `CALibrate:INTERNal:STATus:SCOPE?` | internal self calibration result of the oscilloscope section (not run / pass / fail / running) | 2-192 |
|  | `CALibrate:INTERNal:STATus?` | internal self calibration result (not run / pass / fail / running) | 2-191 |
| `CLEAR` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 2-213 |
|  | `CONFIGuration:ANALOg:BANDWidth?` | the unit's licensed analog bandwidth (hertz) | 2-215 |
|  | `CONFIGuration:ANALOg:MAXSAMPLERate?` | the unit's maximum analog sample rate (samples per second) | 2-216 |
|  | `CONFIGuration:ANALOg:NUMCHANnels?` | number of analog channels the unit has | 2-216 |
|  | `DIAg:RESUlt:FLAg?` | internal diagnostics result (pass / fail / not run) | 2-260 |
|  | `DIAg:RESUlt:LOG?` | internal diagnostics log: each test and its result | 2-261 |
| `DIAg:SELect ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-261 |
| `DIAg:STATE ABORt` |  | stop the internal diagnostics at the end of the loop running | 2-262 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-262 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-312 |
| `REBOOT` |  | restart the scope, as a press of the power button (it powers back on after about 5 s) | 2-502 |

## Not in the manual

- `MEASUrement:MEAS{m}:SHOWSTATISTICS {state}`: Not explained in the manual (it only appears in a listing on p. C-13). Found by reading MEASUrement? before and after tapping the setting on screen. ON, OFF, 1 and 0 accepted and read back on an MDO34.
