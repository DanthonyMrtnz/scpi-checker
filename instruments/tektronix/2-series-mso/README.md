---
name: Tektronix 2 Series MSO
maker: Tektronix
family: 2 Series MSO
models: MSO22, MSO24
verified_on: none yet
firmware: none yet
date: none yet
status: not-verified
manual: 4/5/6 Series MSO Programmer Manual
manual_number: 077-1305-25
commands: 66
---

# Tektronix 2 Series MSO

## Notes

- Not yet sent to a 2 Series scope.
- Some commands need something not every instrument has: the built-in generator (`AFG`). They are marked in the tables, and the script leaves out the ones yours does not have.
- Pages are from the 4/5/6 Series manual, not the 2 Series' own. Not yet confirmed on a 2 Series scope.

## Commands

Pages are from the 4/5/6 Series MSO Programmer Manual, 077-1305-25. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-421 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-423 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-429 |
| `CH{ch}:POSition {v}` |  | channel vertical position (divisions from the center line) | 2-430 |
|  | `CH{ch}:PRObe:GAIN?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-433 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-444 |
| `DISplay:GLObal:CH{ch}:STATE ON` |  | channel shown on screen (on / off) | 2-483 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:MODe {mode}` | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-648 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-649 |
| `HORizontal:MODE {mode}` | `HORizontal:MODE?` | horizontal mode (main / XY / roll on some scopes; auto / manual on others, manual = the record length and sample rate are set by command) | 2-661 |
| `HORizontal:POSition {v}` | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-665 |
| `HORizontal:RECOrdlength {n}` | `HORizontal:RECOrdlength?` | record length (memory depth, points) | 2-666 |
|  | `HORizontal:SAMPLERate?` | sample rate (samples per second) | 2-666 |
| `HORizontal:SCAle {s}` | `HORizontal:SCAle?` | horizontal scale (seconds per division) | 2-668 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `TRIGger FORCe` |  | force one trigger now, without waiting for a trigger event | 2-1751 |
| `TRIGger:A SETLevel` |  | set the trigger level to the middle of the signal (50 %) | 2-1751 |
| `TRIGger:A:EDGE:SLOpe {slope}` |  | trigger slope (rising / falling) | 2-1880 |
| `TRIGger:A:EDGE:SOUrce {src}` |  | edge trigger source | 2-1880 |
| `TRIGger:A:LEVel:CH{ch} {v}` |  | trigger level (volts) | 2-1881 |
| `TRIGger:A:MODe {mode}` |  | trigger sweep (auto / normal, single on some scopes) | 2-1910 |
|  | `TRIGger:STATE?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-1918 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `ACQuire:MODe {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 2-166 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-168 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-170 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-170 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-459 |
| `DATa:ENCdg ASCII` |  | format the waveform data is sent in (ASCII / binary) | 2-466 |
| `DATa:SOUrce CH{ch}` |  | waveform the next waveform-data read is taken from | 2-470 |
| `DATa:STARt {n}` |  | first point of the waveform record sent | 2-471 |
| `DATa:STOP {n}` |  | last point of the waveform record sent | 2-472 |
| `DATa:WIDth {width}` |  | bytes per waveform data point (1 / 2) | 2-473 |
| `WFMOutpre:BYT_Nr {n}` | `WFMOutpre:BYT_Nr?` | bytes per waveform data point (1 / 2) | 2-1939 |
|  | `WFMOutpre:NR_Pt?` | number of points in the waveform data sent | 2-1942 |
|  | `WFMOutpre:XINcr?` | time between waveform data points (seconds) | 2-1948 |
|  | `WFMOutpre:XZEro?` | time of the waveform's first data point from the trigger (seconds) | 2-1949 |
|  | `WFMOutpre:YMUlt?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-1949 |
|  | `WFMOutpre:YOFf?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-1950 |
|  | `WFMOutpre:YZEro?` | waveform vertical offset (volts), to turn data points into volts | 2-1951 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `MEASUrement:ADDMEAS {type}` |  | add a measurement of the type named (it takes the next free slot, MEAS1, MEAS2, …) | 2-735 |
|  | `MEASUrement:MEAS1:RESUlts:CURRentacq:MEAN?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 2-920 |
| `MEASUrement:MEAS1:SOURCE CH{ch}` |  | channel the single quick measurement is taken on (the immediate one, off screen, or slot 1 where the scope has none) | 2-929 |
| `MEASUrement:MEAS1:TYPe {type}` |  | what the single quick measurement measures (the immediate one, off screen, or slot 1 where the scope has none) (mean, frequency, peak-to-peak, …) | 2-957 |
| `MEASUrement:MEAS{m}:DISPlaystat:ENABle {state}` | `MEASUrement:MEAS{m}:DISPlaystat:ENABle?` | measurement statistics shown on screen (on / off) | 2-828 |
| `MEASUrement:MEAS{m}:POPUlation:LIMIT:STATE {state}` | `MEASUrement:MEAS{m}:POPUlation:LIMIT:STATE?` | a measurement slot's statistics held to a set number of acquisitions (on / off) | 2-901 |
| `MEASUrement:MEAS{m}:POPUlation:LIMIT:VALue {n}` | `MEASUrement:MEAS{m}:POPUlation:LIMIT:VALue?` | number of acquisitions a measurement slot's statistics are held to | 2-902 |
|  | `MEASUrement:MEAS{m}:RESUlts:ALLAcqs:MEAN?` | a measurement slot's mean over all acquisitions since its statistics were cleared | 2-918 |
|  | `MEASUrement:MEAS{m}:RESUlts:ALLAcqs:POPUlation?` | acquisitions a measurement slot's statistics hold (all acquisitions since the clear) | 2-919 |
| `MEASUrement:MEAS{m}:SOURCE CH{ch}` |  | channel a measurement slot is taken on | 2-929 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-957 |

### Built-in generator

| Command | Query | What it does | Page |
|---|---|---|---|
| `AFG:AMPLitude {amp}` |  | the scope's built-in generator: amplitude (volts peak-to-peak, into the load set) *(needs AFG)* | 2-188 |
| `AFG:FREQuency {freq}` |  | the scope's built-in generator: frequency (hertz) *(needs AFG)* | 2-190 |
| `AFG:FUNCtion {func}` |  | the scope's built-in generator: waveform shape (sine, square, DC, …) *(needs AFG)* | 2-191 |
| `AFG:OFFSet {v}` |  | the scope's built-in generator: DC offset (volts) *(needs AFG)* | 2-194 |
| `AFG:OUTPut:LOAd:IMPEDance {load}` |  | the scope's built-in generator: the load its amplitude is set for (50 Ω / high impedance) *(needs AFG)* | 2-194 |
| `AFG:OUTPut:STATE {state}` |  | the scope's built-in generator: output (on / off) *(needs AFG)* | 2-195 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-670 |
|  | `*OPT?` | installed options (their codes) | 2-1006 |
| `*RST` |  | reset to the default setup | 2-1235 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-1919 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-203 |
| `CALibrate:INTERNal` |  | start the internal self calibration | 2-412 |
|  | `CALibrate:INTERNal:STATus?` | self calibration still running? (asked until the scope answers done) | 2-413 |
| `CLEAR` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 2-456 |
|  | `CONFIGuration:ANALOg:BANDWidth?` | the unit's licensed analog bandwidth (hertz) | 2-457 |
| `FACtory` |  | reset to the default setup | 2-618 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-631 |
