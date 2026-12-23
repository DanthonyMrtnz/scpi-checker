---
name: Rigol MSO5000 Series
maker: Rigol
family: MSO5000
models: MSO5072, MSO5074, MSO5102, MSO5104, MSO5204, MSO5354
verified_on: MSO5354
firmware: 00.01.03.03.00
date: 2026-11-19
status: verified
manual: MSO5000 Series Programming Guide
manual_number: May 2025 edition
commands: 77
---

# Rigol MSO5000 Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| MSO5354 | 00.01.03.03.00 | 2026-11-19 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Firmware differences

Seen on one MSO5354 before and after its update. The update also changed its network address.

| Command or behavior | 0A.01.03.00.01 | 00.01.03.03.00 |
|---|---|---|
| `:CURSor:MANual:SOURce?` | answers | error -200 and no answer; the write is still accepted |

## Commands

Pages are from the MSO5000 Series Programming Guide, May 2025 edition. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `:CHANnel{ch}:BWLimit {bw}` | `:CHANnel{ch}:BWLimit?` | channel bandwidth limit | 2-46 |
| `:CHANnel{ch}:COUPling {mode}` | `:CHANnel{ch}:COUPling?` | channel input coupling (DC / AC; ground or DC reject on some scopes) | 2-47 |
| `:CHANnel{ch}:DISPlay OFF` |  | channel shown on screen (on / off) | 2-47 |
| `:CHANnel{ch}:DISPlay ON` | `:CHANnel{ch}:DISPlay?` | channel shown on screen (on / off) | 2-47 |
| `:CHANnel{ch}:INVert {state}` | `:CHANnel{ch}:INVert?` | channel waveform inverted (on / off) | 2-47 |
| `:CHANnel{ch}:OFFSet {v}` | `:CHANnel{ch}:OFFSet?` | channel vertical offset (volts) | 2-48 |
| `:CHANnel{ch}:PROBe {atten}` | `:CHANnel{ch}:PROBe?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 2-49 |
| `:CHANnel{ch}:SCALe {v}` | `:CHANnel{ch}:SCALe?` | channel vertical scale (volts per division) | 2-49 |
| `:CHANnel{ch}:UNITs {units}` | `:CHANnel{ch}:UNITs?` | channel unit (volts, amps, …) | 2-50 |
| `:CHANnel{ch}:VERNier {state}` | `:CHANnel{ch}:VERNier?` | channel fine vertical scale (on / off) | 2-50 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
| `:ACQuire:MDEPth {n}` | `:ACQuire:MDEPth?` | record length (memory depth, points) | 2-4 |
|  | `:ACQuire:SRATe?` | sample rate (samples per second) | 2-5 |
| `:TIMebase:DELay:ENABle {state}` | `:TIMebase:DELay:ENABle?` | zoomed timebase (on / off) | 2-172 |
| `:TIMebase:HREFerence:MODE {mode}` | `:TIMebase:HREFerence:MODE?` | point the horizontal scale expands around | 2-174 |
| `:TIMebase:MAIN:OFFSet {t}` | `:TIMebase:MAIN:OFFSet?` | horizontal delay from the trigger (seconds) | 2-173 |
| `:TIMebase:MAIN:SCALe {s}` | `:TIMebase:MAIN:SCALe?` | horizontal scale (seconds per division) | 2-173 |
| `:TIMebase:MODE {mode}` | `:TIMebase:MODE?` | horizontal mode (main / XY / roll on some scopes; auto / manual on others, manual = the record length and sample rate are set by command) | 2-174 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `:TRIGger:COUPling {mode}` | `:TRIGger:COUPling?` | trigger coupling | 2-178 |
| `:TRIGger:EDGE:LEVel {v}` | `:TRIGger:EDGE:LEVel?` | trigger level (volts) | 2-181 |
| `:TRIGger:EDGE:SLOPe {slope}` | `:TRIGger:EDGE:SLOPe?` | trigger slope (rising / falling) | 2-181 |
| `:TRIGger:EDGE:SOURce {src}` | `:TRIGger:EDGE:SOURce?` | edge trigger source | 2-181 |
| `:TRIGger:HOLDoff {t}` | `:TRIGger:HOLDoff?` | trigger holdoff (seconds) | 2-179 |
| `:TRIGger:MODE {type}` | `:TRIGger:MODE?` | trigger type (edge, pulse, slope, …) | 2-178 |
| `:TRIGger:NREJect {state}` | `:TRIGger:NREJect?` | trigger noise rejection (on / off) | 2-180 |
|  | `:TRIGger:STATus?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 2-178 |
| `:TRIGger:SWEep {mode}` | `:TRIGger:SWEep?` | trigger sweep (auto / normal, single on some scopes) | 2-179 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
| `:ACQuire:AVERages {n}` | `:ACQuire:AVERages?` | waveforms averaged in average mode | 2-4 |
| `:ACQuire:TYPE {mode}` | `:ACQuire:TYPE?` | acquisition mode (normal or sample, peak detect, average, …) | 2-5 |
| `:CLEar` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 2-2 |
| `:RUN` |  | start acquiring | 2-2 |
| `:STOP` |  | stop acquiring | 2-2 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:WAVeform:DATA?` | the waveform's data points (in digitizer levels) | 2-246 |
| `:WAVeform:FORMat ASCii` | `:WAVeform:FORMat?` | format the waveform data is sent in (ASCII / binary) | 2-245 |
| `:WAVeform:MODE NORMal` | `:WAVeform:MODE?` | which points the waveform data read takes (the screen's / the whole record) | 2-245 |
|  | `:WAVeform:POINts?` | number of points in the waveform data sent | 2-246 |
|  | `:WAVeform:PREamble?` | the waveform data's format, point count and scale factors, in one reply | 2-250 |
| `:WAVeform:SOURce CHANnel{ch}` | `:WAVeform:SOURce?` | waveform the next waveform-data read is taken from | 2-244 |
| `:WAVeform:STARt {n}` |  | first point of the waveform record sent | 2-249 |
| `:WAVeform:STOP {n}` |  | last point of the waveform record sent | 2-250 |
|  | `:WAVeform:XINCrement?` | time between waveform data points (seconds) | 2-247 |
|  | `:WAVeform:XORigin?` | time of the waveform's first data point from the trigger (seconds) | 2-248 |
|  | `:WAVeform:YINCrement?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 2-248 |
|  | `:WAVeform:YORigin?` | waveform vertical offset (volts), to turn data points into volts | 2-249 |
|  | `:WAVeform:YREFerence?` | waveform vertical position (digitizer levels), to turn data points into volts | 2-249 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `:MEASure:AREA {area}` | `:MEASure:AREA?` | part of the waveform measured (whole screen / between cursors) | 2-121 |
| `:MEASure:CLEar ALL` |  | remove every measurement from the screen | 2-115 |
|  | `:MEASure:ITEM? {item},CHANnel{ch}` | a measurement's value on the last acquisition | 2-120 |
| `:MEASure:MODE {mode}` | `:MEASure:MODE?` | measurement mode (normal / precision) | 2-115 |
| `:MEASure:SOURce CHANnel{ch}` | `:MEASure:SOURce?` | channel the measurements are taken on | 2-114 |
| `:MEASure:STATistic:DISPlay {state}` | `:MEASure:STATistic:DISPlay?` | measurement statistics shown on screen (on / off) | 2-119 |
| `:MEASure:STATistic:ITEM FREQuency,CHANnel{ch}` |  | add a frequency measurement with statistics | 2-119 |
| `:MEASure:STATistic:ITEM VAVG,CHANnel{ch}` |  | add a mean-voltage measurement with statistics | 2-119 |
| `:MEASure:STATistic:ITEM VPP,CHANnel{ch}` |  | add a peak-to-peak voltage measurement with statistics | 2-119 |
| `:MEASure:STATistic:ITEM VRMS,CHANnel{ch}` |  | add an RMS-voltage measurement with statistics | 2-119 |
|  | `:MEASure:STATistic:ITEM? AVERages,{item},CHANnel{ch}` | a measurement's mean over its statistics | 2-119 |
|  | `:MEASure:STATistic:ITEM? CNT,{item},CHANnel{ch}` | acquisitions a measurement's statistics hold | 2-119 |
|  | `:MEASure:STATistic:ITEM? DEViation,{item},CHANnel{ch}` | a measurement's standard deviation over its statistics | 2-119 |
| `:MEASure:STATistic:RESet` |  | reset the measurement statistics (count back to zero) | 2-119 |

### Cursors

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:CURSor:MANual:AXValue?` | time at cursor A | 2-60 |
| `:CURSor:MANual:CAX {x}` | `:CURSor:MANual:CAX?` | cursor A's horizontal position | 2-58 |
| `:CURSor:MANual:CBX {x}` | `:CURSor:MANual:CBX?` | cursor B's horizontal position | 2-58 |
| `:CURSor:MANual:SOURce CHANnel{ch}` |  | channel the cursors read | 2-57 |
| `:CURSor:MANual:TYPE {type}` | `:CURSor:MANual:TYPE?` | manual cursor type (time / voltage) | 2-56 |
|  | `:CURSor:MANual:XDELta?` | time between cursors A and B | 2-60 |
| `:CURSor:MODE {mode}` | `:CURSor:MODE?` | cursor mode (off / manual / track) | 2-55 |

### Front panel

| Command | Query | What it does | Page |
|---|---|---|---|
| `:SYSTem:KEY:PRESs {button}` |  | press a front-panel button (named in the command) | 2-165 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
| `*CLS` |  | clear the status registers and the error queue | 2-80 |
| `*ESE {mask}` |  | events the event status register reports | 2-80 |
|  | `*ESR?` | event status register (reading it clears it) | 2-81 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-81 |
|  | `*OPC?` | wait for the commands before it to finish (answers 1) | 2-81 |
| `*RST` |  | reset to the default setup | 2-82 |
|  | `*STB?` | status byte | 2-82 |
| `:CAL:STAR` |  | start the self calibration | [note](#not-in-the-manual) |
|  | `:SYSTem:ERRor?` | next entry of the error queue (0 = no error) | 2-164 |
|  | `:SYSTem:OPTion:STATus? {type}` | whether an option is installed (1 / 0) | 2-168 |
|  | `:SYSTem:RAMount?` | number of analog channels | 2-169 |

## Not in the manual

- `:CAL:STAR`: From a Rigol support article (2021-06-16), 'How to start self-calibration by using SCPI command in MSO5000/8000/7000/DS8000-R'. Works with the SelfCal page open; disconnect every input first. Confirmed on an MSO5000 Series scope.
