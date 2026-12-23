---
name: Keysight InfiniiVision 3000 X-Series
maker: Keysight
family: InfiniiVision 3000 X-Series
models: DSO-X 3012A, DSO-X 3014A, DSO-X 3024A, DSO-X 3032A, DSO-X 3034A, DSO-X 3052A, DSO-X 3054A, DSO-X 3102A, DSO-X 3104A, MSO-X 3012A, MSO-X 3014A, MSO-X 3024A, MSO-X 3032A, MSO-X 3034A, MSO-X 3052A, MSO-X 3054A, MSO-X 3102A, MSO-X 3104A
verified_on: DSO-X 3024A
firmware: 02.50.2019022736
date: 2026-11-05
status: partly-verified
manual: InfiniiVision 3000 X-Series Programmer's Guide
manual_number: 9018-06894
commands: 158
---

# Keysight InfiniiVision 3000 X-Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| DSO-X 3024A | 02.50.2019022736 | 2026-11-05 | USB |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Notes

- The built-in waveform generator commands were refused because that scope does not have the option. Some other rows were not sent.
- Some commands need something not every instrument has: the digital voltmeter (`DVM`), the built-in generator (`WAVEGEN`). They are marked in the tables, and the script leaves out the ones yours does not have.

## Commands

Pages are from the InfiniiVision 3000 X-Series Programmer's Guide, 9018-06894. The same list as a spreadsheet: [commands.csv](commands.csv).

### Channels

| Command | Query | What it does | Page |
|---|---|---|---|
| `:BLANk CHANnel{ch}` |  | take a channel off the screen | 212 |
| `:CHANnel{ch}:BANDwidth {limit}` | `:CHANnel{ch}:BANDwidth?` | channel bandwidth limit (hertz) | 278 |
| `:CHANnel{ch}:BWLimit {bw}` |  | channel bandwidth limit | 279 |
| `:CHANnel{ch}:COUPling {mode}` |  | channel input coupling (DC / AC; ground or DC reject on some scopes) | 280 |
| `:CHANnel{ch}:DISPlay 0` |  | channel shown on screen (on / off) | 281 |
| `:CHANnel{ch}:DISPlay 1` | `:CHANnel{ch}:DISPlay?` | channel shown on screen (on / off) | 281 |
| `:CHANnel{ch}:IMPedance {z}` | `:CHANnel{ch}:IMPedance?` | channel input impedance (50 Ω / 1 MΩ) | 282 |
| `:CHANnel{ch}:INVert {state}` | `:CHANnel{ch}:INVert?` | channel waveform inverted (on / off) | 283 |
| `:CHANnel{ch}:OFFSet {v}` | `:CHANnel{ch}:OFFSet?` | channel vertical offset (volts) | 285 |
| `:CHANnel{ch}:PROBe {atten}` | `:CHANnel{ch}:PROBe?` | channel probe factor: attenuation, or gain (its inverse) on some scopes (1 = no probe factor) | 286 |
|  | `:CHANnel{ch}:PROBe:ID?` | type of probe connected to a channel | 289 |
| `:CHANnel{ch}:PROBe:SKEW {t}` |  | channel deskew: time the channel's waveform is shifted (seconds) | 290 |
| `:CHANnel{ch}:RANGe {v}` |  | full-scale vertical range of a channel (volts) | 293 |
| `:CHANnel{ch}:SCALe {v}` | `:CHANnel{ch}:SCALe?` | channel vertical scale (volts per division) | 294 |
| `:CHANnel{ch}:UNITs {units}` |  | channel unit (volts, amps, …) | 295 |
| `:CHANnel{ch}:VERNier {state}` |  | channel fine vertical scale (on / off) | 296 |
| `:VIEW CHANnel{ch}` |  | show a channel on screen | 240 |

### Time base

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:ACQuire:POINts?` | record length (memory depth, points) | 246 |
|  | `:ACQuire:SRATe?` | sample rate (samples per second) | 252 |
| `:TIMebase:MODE {mode}` |  | time base mode (main / window / XY / roll) | 903 |
| `:TIMebase:POSition {t}` |  | horizontal delay from the trigger (seconds) | 904 |
| `:TIMebase:POSition {v}` | `:TIMebase:POSition?` | horizontal position of the trigger point (seconds from the center of the screen, or percent of the record before the trigger, as the scope takes it) | 904 |
| `:TIMebase:RANGe {s}` | `:TIMebase:RANGe?` | full-screen time span (seconds) | 905 |
| `:TIMebase:REFerence {ref}` |  | point the horizontal scale expands around | 906 |
| `:TIMebase:SCALe {s}` | `:TIMebase:SCALe?` | horizontal scale (seconds per division) | 907 |
| `:TIMebase:VERNier {state}` |  | fine adjustment of the time per division (on / off) | 908 |

### Trigger

| Command | Query | What it does | Page |
|---|---|---|---|
| `:MEASure:COUNter CHANnel{ch}` | `:MEASure:COUNter?` | frequency counter measurement on a channel | 437 |
|  | `:TER?` | trigger status (waiting / armed / ready, triggered, auto, stopped) | 239 |
| `:TRIGger:EDGE:COUPling {mode}` | `:TRIGger:EDGE:COUPling?` | trigger coupling | 938 |
| `:TRIGger:EDGE:LEVel {v}` |  | trigger level (volts) | 939 |
| `:TRIGger:EDGE:LEVel {v},EXTernal` |  | trigger level for the external trigger input (volts) | 939 |
| `:TRIGger:EDGE:REJect {reject}` |  | filter in the edge trigger path (off / low-frequency reject / high-frequency reject) | 940 |
| `:TRIGger:EDGE:SLOPe {slope}` |  | trigger slope (rising / falling) | 941 |
| `:TRIGger:EDGE:SOURce EXTernal` |  | edge trigger from the external trigger input | 942 |
| `:TRIGger:EDGE:SOURce {src}` |  | edge trigger source | 942 |
| `:TRIGger:FORCe` |  | force one trigger now, without waiting for a trigger event | 916 |
| `:TRIGger:HFReject {state}` |  | high-frequency reject filter in the trigger path (on / off) | 917 |
| `:TRIGger:HOLDoff {t}` |  | trigger holdoff (seconds) | 918 |
| `:TRIGger:LEVel:ASETup` |  | set the trigger level to the middle of the signal (50 %) | 919 |
| `:TRIGger:MODE {mode}` |  | trigger type (edge, pulse, slope, …) | 922 |
| `:TRIGger:NREJect {state}` |  | trigger noise reject (on / off) | 923 |
| `:TRIGger:SWEep {mode}` |  | trigger sweep mode (auto / normal) | 924 |

### Acquisition

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:ACQuire:COMPlete?` | how full the acquisition must be to count as complete (percent) | 243 |
| `:ACQuire:COUNt {n}` |  | waveforms averaged in average mode | 244 |
| `:ACQuire:MODE {mode}` |  | acquisition memory mode (real time / segmented) | 245 |
| `:ACQuire:TYPE {mode}` |  | acquisition mode (normal or sample, peak detect, average, …) | 253 |
| `:DIGitize` |  | acquire once on every channel shown, then stop | 213 |
| `:DIGitize CHANnel{ch}` |  | acquire once on the named channel, then stop | 213 |
| `:SINGle` |  | take one acquisition, then stop (single) | 236 |
| `:{state}` |  | acquiring (run / stop) | 170 |

### Waveform data

| Command | Query | What it does | Page |
|---|---|---|---|
| `:WAVeform:BYTeorder {value}` |  | byte order of 16-bit waveform data (high byte first / low byte first) | 1001 |
|  | `:WAVeform:COUNt?` | averages behind each waveform point | 1002 |
|  | `:WAVeform:DATA?` | the waveform's data points (in digitizer levels) | 1003 |
| `:WAVeform:FORMat ASCii` |  | format the waveform data is sent in (ASCII / binary) | 1005 |
| `:WAVeform:POINts {n}` | `:WAVeform:POINts?` | number of points the waveform read returns | 1006 |
| `:WAVeform:POINts:MODE NORMal` |  | first point of the waveform record sent | 1008 |
| `:WAVeform:POINts:MODE {mode}` |  | which data the waveform read takes (normal / maximum / raw) | 1008 |
|  | `:WAVeform:PREamble?` | the waveform data's format, point count and scale factors, in one reply | 1010 |
| `:WAVeform:SOURce CHANnel{ch}` | `:WAVeform:SOURce?` | waveform the next waveform-data read is taken from | 1015 |
|  | `:WAVeform:TYPE?` | acquisition type the waveform data came from | 1020 |
| `:WAVeform:UNSigned {state}` |  | waveform data sent as unsigned numbers (on / off) | 1021 |
|  | `:WAVeform:XINCrement?` | time between waveform data points (seconds) | 1023 |
|  | `:WAVeform:XORigin?` | time of the waveform's first data point from the trigger (seconds) | 1024 |
|  | `:WAVeform:XREFerence?` | data point the horizontal origin belongs to | 1025 |
|  | `:WAVeform:YINCrement?` | waveform vertical scale factor (volts per digitizer level), to turn data points into volts | 1026 |
|  | `:WAVeform:YORigin?` | waveform vertical offset (volts), to turn data points into volts | 1027 |
|  | `:WAVeform:YREFerence?` | waveform vertical position (digitizer levels), to turn data points into volts | 1028 |

### Measurements

| Command | Query | What it does | Page |
|---|---|---|---|
| `:MEASure:CLEar` |  | remove every measurement from the screen | 436 |
| `:MEASure:DEFine DELay,{spec}` |  | which edges the delay measurement uses | 438 |
| `:MEASure:DEFine THResholds,STANdard` |  | measurement thresholds back to the standard 10 / 50 / 90 percent | 438 |
|  | `:MEASure:DELay? CHANnel{ch},CHANnel{ch2}` | delay between an edge on one channel and an edge on another (seconds) | 441 |
|  | `:MEASure:DUTYcycle? CHANnel{ch}` | positive duty cycle (percent) | 449 |
|  | `:MEASure:FALLtime? CHANnel{ch}` | fall time (seconds) | 450 |
|  | `:MEASure:FREQuency? CHANnel{ch}` | frequency (hertz) | 451 |
|  | `:MEASure:PERiod? CHANnel{ch}` | period (seconds) | 459 |
|  | `:MEASure:RESults?` | the single quick measurement's value on the last acquisition (the immediate one, off screen, or slot 1 where the scope has none; no statistics) | 464 |
|  | `:MEASure:RISetime? CHANnel{ch}` | rise time (seconds) | 467 |
| `:MEASure:SOURce CHANnel{ch}` |  | channel a measurement slot is taken on | 470 |
| `:MEASure:STATistics COUNt;:MEASure:RESults?` |  | acquisitions a measurement's statistics hold | 472 |
| `:MEASure:STATistics CURRent;:MEASure:RESults?` |  | a measurement slot's value on the last acquisition (not its statistics) | 472 |
| `:MEASure:STATistics MEAN;:MEASure:RESults?` |  | a measurement's mean over its statistics | 472 |
| `:MEASure:STATistics STDDev;:MEASure:RESults?` |  | a measurement's standard deviation over its statistics | 472 |
| `:MEASure:STATistics {mode}` |  | measurement statistics mode (which statistics the scope keeps or reports) | 472 |
| `:MEASure:STATistics:DISPlay {state}` | `:MEASure:STATistics:DISPlay?` | measurement statistics shown on screen (on / off) | 473 |
| `:MEASure:STATistics:INCRement` |  | add one more reading to the measurement statistics | 474 |
| `:MEASure:STATistics:MCOunt {n}` |  | acquisitions the measurement statistics weigh or hold (weighting / count limit) | 475 |
| `:MEASure:STATistics:RESet` |  | reset the measurement statistics (count back to zero) | 476 |
| `:MEASure:STATistics:RSDeviation {state}` |  | standard deviation shown as a relative value (on / off) | 477 |
|  | `:MEASure:TEDGe? +{occurrence},CHANnel{ch}` | time of the numbered edge on screen (seconds) | 478 |
|  | `:MEASure:VAMPlitude? CHANnel{ch}` | amplitude, top minus base (volts) | 482 |
| `:MEASure:VAVerage CHANnel{ch}` |  | add a mean-voltage measurement with statistics | 483 |
|  | `:MEASure:VAVerage? CHANnel{ch}` | average voltage | 483 |
|  | `:MEASure:VBASe? CHANnel{ch}` | base level of the waveform (volts) | 484 |
|  | `:MEASure:VMAX? CHANnel{ch}` | highest voltage | 485 |
|  | `:MEASure:VMIN? CHANnel{ch}` | lowest voltage | 486 |
| `:MEASure:VPP CHANnel{ch}` |  | add a peak-to-peak voltage measurement with statistics | 487 |
|  | `:MEASure:VPP? CHANnel{ch}` | peak-to-peak voltage | 487 |
| `:MEASure:VRMS DISPlay,AC,CHANnel{ch}` |  | RMS voltage over the screen, DC removed | 489 |
|  | `:MEASure:VRMS? DISPlay,AC,CHANnel{ch}` | RMS voltage over the screen, DC removed | 489 |
|  | `:MEASure:VRMS? DISPlay,DC,CHANnel{ch}` | RMS voltage over the screen, DC included | 489 |
|  | `:MEASure:VTIMe? {t},CHANnel{ch}` | voltage at a given time (volts) | 490 |
|  | `:MEASure:VTOP? CHANnel{ch}` | top level of the waveform (volts) | 491 |
| `:MEASure:WINDow {type}` |  | part of the display measurements are taken from (main / zoom / auto / gate) | 492 |

### Cursors

| Command | Query | What it does | Page |
|---|---|---|---|
| `:MARKer:MODE {mode}` |  | cursor mode (off / manual / measurement / waveform) | 401 |
| `:MARKer:X1Position {t}` |  | X1 cursor position (seconds) | 402 |
| `:MARKer:X1Y1source CHANnel{ch}` |  | source of the first cursor pair | 403 |
| `:MARKer:X2Position {t}` |  | X2 cursor position (seconds) | 404 |
| `:MARKer:X2Y2source CHANnel{ch}` |  | source of the second cursor pair | 405 |
|  | `:MARKer:XDELta?` | time between the X cursors | 406 |
| `:MARKer:XUNits {units}` |  | unit of the X cursors | 407 |
| `:MARKer:Y1Position {v}` |  | Y1 cursor position (volts) | 409 |
| `:MARKer:Y2Position {v}` |  | Y2 cursor position (volts) | 411 |
|  | `:MARKer:YDELta?` | voltage between the Y cursors | 413 |
| `:MARKer:YUNits {units}` |  | unit of the Y cursors | 414 |

### Digital voltmeter

| Command | Query | What it does | Page |
|---|---|---|---|
| `:DVM:ARANge {state}` |  | digital voltmeter auto range (on / off) *(needs DVM)* | 330 |
|  | `:DVM:CURRent?` | the digital voltmeter's reading (the large number at the top of its readout) *(needs DVM)* | 331 |
| `:DVM:ENABle 0` |  | digital voltmeter (on / off) *(needs DVM)* | 332 |
| `:DVM:ENABle {state}` |  | digital voltmeter (on / off) *(needs DVM)* | 332 |
|  | `:DVM:FREQuency?` | the digital voltmeter's frequency reading of its channel (hertz) *(needs DVM)* | 333 |
| `:DVM:MODE {mode}` | `:DVM:MODE?` | digital voltmeter mode (DC, AC RMS, AC+DC RMS, frequency on some scopes, off = removed) *(needs DVM)* | 334 |
| `:DVM:SOURce CHANnel{ch}` | `:DVM:SOURce?` | channel the digital voltmeter reads *(needs DVM)* | 335 |

### Built-in generator

| Command | Query | What it does | Page |
|---|---|---|---|
| `:WGEN:FREQuency {freq}` |  | the scope's built-in generator: frequency (hertz) *(needs WAVEGEN)* | 1042 |
| `:WGEN:FUNCtion {func}` |  | the scope's built-in generator: waveform shape (sine, square, DC, …) *(needs WAVEGEN)* | 1043 |
| `:WGEN:OUTPut {state}` |  | the scope's built-in generator: output (on / off) *(needs WAVEGEN)* | 1062 |
| `:WGEN:OUTPut:LOAD {load}` |  | the scope's built-in generator: the load its amplitude is set for (50 Ω / high impedance) *(needs WAVEGEN)* | 1063 |
| `:WGEN:VOLTage {amp}` |  | the scope's built-in generator: amplitude (volts peak-to-peak, into the load set) *(needs WAVEGEN)* | 1066 |
| `:WGEN:VOLTage:OFFSet {v}` |  | the scope's built-in generator: DC offset (volts) *(needs WAVEGEN)* | 1069 |
|  | `:WGEN?` | every setting of the built-in waveform generator *(needs WAVEGEN)* | 1032 |

### External trigger input

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:EXTernal:BWLimit?` | bandwidth limit of the external trigger input | 338 |
| `:EXTernal:PROBe {atten}` |  | probe attenuation for the external trigger input | 339 |
|  | `:EXTernal:RANGe?` | range of the external trigger input (volts) | 340 |
| `:EXTernal:UNITs {units}` |  | unit of the external trigger input (volts / amps) | 341 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
| `*CLS` |  | clear the status registers and the error queue | 178 |
| `*ESE {mask}` |  | events the event status register reports | 179 |
|  | `*ESR?` | event status register (reading it clears it) | 181 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 183 |
| `*OPC` | `*OPC?` | set the operation-complete bit once the commands before it finish | 185 |
|  | `*OPT?` | installed options (their codes) | 186 |
| `*RST` |  | reset to the default setup | 189 |
|  | `*STB?` | status byte | 195 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 198 |
|  | `:AER?` | trigger-armed event register; the read clears it | 206 |
|  | `:CALibrate:DATE?` | date of the last user calibration | 267 |
|  | `:CALibrate:LABel?` | label saved with the calibration | 268 |
|  | `:CALibrate:OUTPut?` | signal on the rear-panel output | 269 |
|  | `:CALibrate:PROTected?` | whether calibration is protected | 270 |
|  | `:CALibrate:STATus?` | result of the last user calibration | 272 |
|  | `:CALibrate:TEMPerature?` | temperature change since the last user calibration | 273 |
|  | `:CALibrate:TIME?` | time of the last user calibration | 274 |
|  | `:CHANnel1:BANDwidth? MAXimum` | the unit's licensed analog bandwidth (hertz) | 278 |
|  | `:CHANnel{ch}:PROTection?` | input protection state of a channel (normal / tripped) | 292 |
| `:DISPlay:CLEar` |  | clear the waveforms on screen (on some scopes also the acquisitions and the measurement statistics) | 319 |
|  | `:OPERegister:CONDition?` | operation status now (measuring / idle, statistics being computed) | 221 |
|  | `:OVLRegister?` | overload register: which 50 ohm inputs have tripped | 227 |
|  | `:SERial?` | serial number | 235 |
|  | `:STATus? CHANnel{ch}` | whether a channel is shown on screen | 237 |
|  | `:SYSTem:ERRor?` | next entry of the error queue (0 = no error) | 884 |
| `:SYSTem:PRESet` |  | recall the factory / default setup (the panel's Default Setup key) | 887 |
