---
name: Tektronix 4, 5 and 6 Series MSO
maker: Tektronix
family: 4 / 5 / 6 Series MSO
models: MSO44, MSO46, MSO54, MSO56, MSO58, MSO58LP, MSO64, MSO68B
verified_on: MSO44, MSO64, MSO54, MSO68B
firmware: 2.12.8.3595, 2.6.38.1348, 2.30.14
date: 2026-12-16
status: verified
manual: 4/5/6 Series MSO Programmer Manual
manual_number: 077-1305-25
commands: 93
---

# Tektronix 4, 5 and 6 Series MSO

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| MSO44 | 2.12.8.3595 | 2026-04-20 | LAN |
| MSO64 | 2.6.38.1348 | 2026-05-13 | LAN |
| MSO54 | 2.12.8.3595 | 2026-12-02 | LAN |
| MSO68B | 2.30.14 | 2026-12-16 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- The generator and voltmeter commands were accepted on the MSO54. An MSO44 without those options refused them on 2026-12-23.
- Some commands need something not every instrument has: the digital voltmeter (`DVM`), the built-in generator (`AFG`). They are marked in the tables, and the script leaves out the ones yours does not have.
- The MSO68B and MSO58LP have a newer manual (077-1898), whose page numbers differ.

## Commands

Pages are from the 4/5/6 Series MSO Programmer Manual, 077-1305-25. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `CH{ch}:BANdwidth {bw}` | `CH{ch}:BANdwidth?` | channel bandwidth limit | 2-421 |
| `CH{ch}:BANdwidth:FILTer:OPTIMIZation {shape}` | `CH{ch}:BANdwidth:FILTer:OPTIMIZation?` | channel bandwidth filter shape (step response / flatness) | 2-421 |
| `CH{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-423 |
| `CH{ch}:OFFSet {v}` | `CH{ch}:OFFSet?` | channel vertical offset (volts) | 2-429 |
| `CH{ch}:POSition {v}` | `CH{ch}:POSition?` | channel vertical position (divisions from the center line) | 2-430 |
|  | `CH{ch}:PRObe:GAIN?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-433 |
| `CH{ch}:SCAle {v}` | `CH{ch}:SCAle?` | channel vertical scale (volts per division) | 2-444 |
| `CH{ch}:TERmination {z}` | `CH{ch}:TERmination?` | channel input impedance (50 Ω / 1 MΩ) | 2-448 |
| `DISplay:GLObal:CH{ch}:STATE OFF` |  | channel shown on screen (on / off) | 2-483 |
| `DISplay:GLObal:CH{ch}:STATE ON` |  | channel shown on screen (on / off) | 2-483 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `HORizontal:DELay:MODe {mode}` | `HORizontal:DELay:MODe?` | horizontal delay (on / off; on = the record is placed by the delay time) | 2-648 |
| `HORizontal:DELay:TIMe {t}` | `HORizontal:DELay:TIMe?` | horizontal delay from the trigger (seconds) | 2-649 |
|  | `HORizontal:MAIn:INTERPRatio?` | interpolation ratio (1 = every sample is real, above 1 = the sample rate is interpolated) | 2-661 |
| `HORizontal:MODE {mode}` | `HORizontal:MODE?` | horizontal mode (main / XY / roll on some scopes; auto / manual on others, manual = the record length and sample rate are set by command) | 2-661 |
| `HORizontal:MODe:MANual:CONFIGure {control}` | `HORizontal:MODe:MANual:CONFIGure?` | what moves when the sample rate is set in manual mode (horizontal scale / record length) | 2-663 |
| `HORizontal:POSition {v}` | `HORizontal:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 2-665 |
| `HORizontal:RECOrdlength {n}` | `HORizontal:RECOrdlength?` | record length (memory depth, points) | 2-666 |
| `HORizontal:SAMPLERate {rate}` | `HORizontal:SAMPLERate?` | sample rate (samples per second) | 2-666 |
| `HORizontal:SCAle {s}` | `HORizontal:SCAle?` | horizontal scale (seconds per division) | 2-668 |

### Reference clock

| Command | Query | What it does | Page |
|---|---|---|---|
| `ROSc:SOUrce {source}` | `ROSc:SOUrce?` | reference oscillator (internal / external) | 2-1234 |
|  | `ROSc:STATE?` | whether the reference oscillator is locked to its source (locked / unlocked) | 2-1235 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `DVM:MEASUrement:FREQuency?` | frequency counter's reading of the trigger signal (hertz) *(needs DVM)* | 2-599 |
| `DVM:TRIGger:FREQuency:COUNTer {state}` | `DVM:TRIGger:FREQuency:COUNTer?` | trigger frequency counter readout shown on screen (on / off) *(needs DVM)* | 2-603 |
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
|  | `ACQuire:NUMACq?` | acquisitions taken since the acquisition started | 2-167 |
| `ACQuire:NUMAVg {n}` |  | waveforms averaged in average mode | 2-168 |
| `ACQuire:STATE {state}` |  | acquiring (run / stop) | 2-170 |
| `ACQuire:STOPAfter {mode}` |  | keep acquiring (run / stop) or stop after one sequence (single) | 2-170 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `CURVe?` | the waveform's data points (in digitizer levels) | 2-459 |
| `DATa:ENCdg ASCII` |  | format the waveform data is sent in (ASCII / binary) | 2-466 |
| `DATa:SOUrce CH{ch}` | `DATa:SOUrce?` | waveform the next waveform-data read is taken from | 2-470 |
| `DATa:SOUrce CH{ch}_D{d}` |  | digital channel the next waveform-data read is taken from | 2-470 |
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
| `MEASUrement:MEAS{m}:DELay:EDGE{n} {edge}` | `MEASUrement:MEAS{m}:DELay:EDGE{n}?` | edge a Delay measurement runs from (1) or to (2): rising / falling | 2-828 |
| `MEASUrement:MEAS{m}:DISPlaystat:ENABle {state}` | `MEASUrement:MEAS{m}:DISPlaystat:ENABle?` | measurement statistics shown on screen (on / off) | 2-828 |
| `MEASUrement:MEAS{m}:POPUlation:GLOBal {state}` |  | a measurement slot follows the global statistics settings (on) or its own (off) | 2-901 |
| `MEASUrement:MEAS{m}:POPUlation:LIMIT:STATE {state}` | `MEASUrement:MEAS{m}:POPUlation:LIMIT:STATE?` | a measurement slot's statistics held to a set number of acquisitions (on / off) | 2-901 |
| `MEASUrement:MEAS{m}:POPUlation:LIMIT:VALue {n}` | `MEASUrement:MEAS{m}:POPUlation:LIMIT:VALue?` | number of acquisitions a measurement slot's statistics are held to | 2-902 |
| `MEASUrement:MEAS{m}:REFLevels{n}:METHod {method}` | `MEASUrement:MEAS{m}:REFLevels{n}:METHod?` | how a measurement's reference levels are set (percent / absolute) | 2-910 |
|  | `MEASUrement:MEAS{m}:RESUlts:ALLAcqs:MEAN?` | a measurement slot's mean over all acquisitions since its statistics were cleared | 2-918 |
|  | `MEASUrement:MEAS{m}:RESUlts:ALLAcqs:POPUlation?` | acquisitions a measurement slot's statistics hold (all acquisitions since the clear) | 2-919 |
|  | `MEASUrement:MEAS{m}:RESUlts:ALLAcqs:STDDev?` | a measurement's standard deviation over its statistics | 2-919 |
| `MEASUrement:MEAS{m}:SOURCE CH{ch}` |  | channel a measurement slot is taken on | 2-929 |
| `MEASUrement:MEAS{m}:SOUrce{n} CH{ch}` | `MEASUrement:MEAS{m}:SOUrce{n}?` | channel a two-source measurement slot takes as its first or second source (Delay) | 2-929 |
| `MEASUrement:MEAS{m}:TYPe {type}` |  | what a measurement slot measures (mean, frequency, peak-to-peak, …) | 2-957 |

### Digital voltmeter

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `DVM:MEASUrement:VALue?` | the digital voltmeter's reading (the large number at the top of its readout) *(needs DVM)* | 2-601 |
| `DVM:MODe {mode}` | `DVM:MODe?` | digital voltmeter mode (DC, AC RMS, AC+DC RMS, frequency on some scopes, off = removed) *(needs DVM)* | 2-602 |
| `DVM:SOUrce CH{ch}` | `DVM:SOUrce?` | channel the digital voltmeter reads *(needs DVM)* | 2-602 |

### Built-in generator

| Command | Query | What it does | Page |
|---|---|---|---|
| `AFG:AMPLitude {amp}` | `AFG:AMPLitude?` | the scope's built-in generator: amplitude (volts peak-to-peak, into the load set) *(needs AFG)* | 2-188 |
| `AFG:FREQuency {freq}` | `AFG:FREQuency?` | the scope's built-in generator: frequency (hertz) *(needs AFG)* | 2-190 |
| `AFG:FUNCtion {func}` | `AFG:FUNCtion?` | the scope's built-in generator: waveform shape (sine, square, DC, …) *(needs AFG)* | 2-191 |
| `AFG:OFFSet {v}` | `AFG:OFFSet?` | the scope's built-in generator: DC offset (volts) *(needs AFG)* | 2-194 |
| `AFG:OUTPut:LOAd:IMPEDance {load}` | `AFG:OUTPut:LOAd:IMPEDance?` | the scope's built-in generator: the load its amplitude is set for (50 Ω / high impedance) *(needs AFG)* | 2-194 |
| `AFG:OUTPut:STATE {state}` | `AFG:OUTPut:STATE?` | the scope's built-in generator: output (on / off) *(needs AFG)* | 2-195 |

### Digital channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `DIGGRP{ch}:D{d}:THReshold {v}` | `DIGGRP{ch}:D{d}:THReshold?` | digital channel logic threshold (volts, or a TTL / ECL preset) | 2-480 |
| `DISplay:WAVEView1:CH{ch}_DALL:STATE {state}` |  | the 8 digital channels of a channel's logic probe shown on screen (on / off) | 2-561 |

### Aux output

| Command | Query | What it does | Page |
|---|---|---|---|
| `AUXout:SOUrce {source}` | `AUXout:SOUrce?` | what the rear-panel Aux Out sends (the A trigger, the reference oscillator on some scopes, a scope event or the AFG's sync pulse) | 2-208 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-670 |
|  | `*OPT?` | installed options (their codes) | 2-1006 |
| `*RST` |  | reset to the default setup | 2-1235 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-1919 |
| `AUTOSet EXECute` |  | autoset: the scope sets its vertical, horizontal and trigger controls for a stable waveform | 2-203 |
|  | `BUSY?` | scope still busy with an operation? (1 = busy, 0 = done) | 2-411 |
| `CALibrate:INTERNal` |  | start the internal self calibration | 2-412 |
|  | `CALibrate:INTERNal:STATus?` | self calibration still running? (asked until the scope answers done) | 2-413 |
| `CLEAR` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 2-456 |
| `DIAg:LOOP:OPTion ONCE` |  | run the internal diagnostics once, not in a loop | 2-476 |
|  | `DIAg:RESUlt:FLAg?` | internal diagnostics result (pass / fail / not run) | 2-478 |
|  | `DIAg:RESUlt:LOG?` | internal diagnostics log: each test and its result | 2-478 |
| `DIAg:SELect ALL` |  | select every internal diagnostic test (selecting runs nothing) | 2-479 |
| `DIAg:STATE EXECute` |  | run the selected internal diagnostics | 2-479 |
| `FACtory` |  | reset to the default setup | 2-618 |
| `HEADer {state}` |  | command header repeated in a reply (off = the value alone) | 2-631 |
