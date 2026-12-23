---
name: Agilent 53131A / 53132A counter
maker: Agilent
family: 53131A / 53132A
models: 53132A
verified_on: 53132A
firmware: 4613
date: 2026-11-20
status: verified
manual: 53131A/132A Universal Counter Programming Guide
manual_number: 53131-90044
commands: 72
---

# Agilent 53131A / 53132A counter

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| 53132A | 4613 | 2026-11-20 | GPIB |

## Commands

Pages are from the 53131A/132A Universal Counter Programming Guide, 53131-90044. The same list as a spreadsheet: [commands.csv](commands.csv).

### Reference clock

| Command | Query | What it does | Page |
|---|---|---|---|
| `:ROSC:EXT:CHEC {state}` | `:ROSC:EXT:CHEC?` | check that the external reference is present (on / off) | 4-92 |
|  | `:ROSC:EXT:FREQ?` | frequency of the external reference in use (hertz; 9.91E37 = internal) | 4-93 |
| `:ROSC:SOUR {source}` | `:ROSC:SOUR?` | reference oscillator (internal / external) | 4-93 |
| `:ROSC:SOUR:AUTO {state}` | `:ROSC:SOUR:AUTO?` | reference oscillator chosen automatically (on / off) | 4-94 |

### Display

| Command | Query | What it does | Page |
|---|---|---|---|
|  | `:DISP:ENAB?` | display on? (1 = on) | 4-37 |
|  | `:DISP:TEXT:FEED?` | what the display shows (the measurement or its statistic) | 4-38 |

### Inputs

| Command | Query | What it does | Page |
|---|---|---|---|
| `:INP{ch}:ATT {atten}` | `:INP{ch}:ATT?` | channel input attenuator (×1 / ×10) | 4-48 |
| `:INP{ch}:COUP {mode}` | `:INP{ch}:COUP?` | channel input coupling (DC / AC) | 4-50 |
| `:INP{ch}:FILT {state}` | `:INP{ch}:FILT?` | channel 100 kHz low-pass filter (on / off) | 4-48 |
| `:INP{ch}:IMP {z}` | `:INP{ch}:IMP?` | channel input impedance (50 Ω / 1 MΩ) | 4-50 |

### Trigger level and slope

| Command | Query | What it does | Page |
|---|---|---|---|
| `:EVEN2:FEED {feed}` | `:EVEN2:FEED?` | channel 2's input: its own, or channel 1's (common) | 4-80 |
| `:EVEN{ch}:HYST:REL {pct}` | `:EVEN{ch}:HYST:REL?` | channel trigger hysteresis (percent; 0 = most sensitive) | 4-81 |
| `:EVEN{ch}:LEV {v}` | `:EVEN{ch}:LEV?` | channel trigger level (volts; writing it turns auto trigger off) | 4-82 |
| `:EVEN{ch}:LEV:AUTO {state}` | `:EVEN{ch}:LEV:AUTO?` | channel auto trigger (on / off) | 4-83 |
| `:EVEN{ch}:LEV:REL {pct}` | `:EVEN{ch}:LEV:REL?` | channel auto-trigger level (percent of the signal) | 4-83 |
| `:EVEN{ch}:SLOP {slope}` | `:EVEN{ch}:SLOP?` | channel trigger slope (positive / negative) | 4-85 |

### Function

| Command | Query | What it does | Page |
|---|---|---|---|
| `:FUNC "FREQ {ch}"` | `:FUNC?` | measure frequency on a channel | 4-89 |
| `:FUNC "PER {ch}"` |  | measure period on a channel | 4-89 |
| `:FUNC "TINT 1,2"` |  | measure the time interval from channel 1 to channel 2 | 4-89 |
| `:FUNC "TOT {ch}"` |  | count events on a channel (totalize) | 4-89 |
| `:FUNC "VOLT:MAX {ch}"` |  | measure the positive peak voltage on a channel | 4-89 |
| `:FUNC "VOLT:MIN {ch}"` |  | measure the negative peak voltage on a channel | 4-89 |

### Gating and arming

| Command | Query | What it does | Page |
|---|---|---|---|
| `:FREQ:ARM:STAR:SOUR {source}` | `:FREQ:ARM:STAR:SOUR?` | frequency gate start (immediate / external arm) | 4-86 |
| `:FREQ:ARM:STOP:DIG {n}` | `:FREQ:ARM:STOP:DIG?` | digits of resolution the frequency gate stops at | 4-86 |
| `:FREQ:ARM:STOP:SOUR {source}` | `:FREQ:ARM:STOP:SOUR?` | frequency gate stop (immediate / external / gate time / digits) | 4-87 |
| `:FREQ:ARM:STOP:TIM {s}` | `:FREQ:ARM:STOP:TIM?` | frequency gate time (seconds) | 4-87 |
| `:FREQ:EXP{ch} {hz}` | `:FREQ:EXP{ch}?` | frequency expected on the channel (hertz; skips the pre-measurement) | 4-88 |
| `:FREQ:EXP{ch}:AUTO {state}` | `:FREQ:EXP{ch}:AUTO?` | pre-measure the channel's frequency before each measurement (on / off) | 4-88 |
| `:TINT:ARM:ESTART:LAY1:SOUR {source}` | `:TINT:ARM:ESTART:LAY1:SOUR?` | time interval start arming, inner layer (immediate / delay time / events) | 4-101 |
| `:TINT:ARM:ESTART:LAY2:SOUR {source}` | `:TINT:ARM:ESTART:LAY2:SOUR?` | time interval start arming, outer layer (immediate / external) | 4-101 |
| `:TINT:ARM:ESTOP:LAY1:SOUR {source}` | `:TINT:ARM:ESTOP:LAY1:SOUR?` | time interval stop arming, inner layer (immediate / delay time / events) | 4-103 |
| `:TINT:ARM:ESTOP:LAY2:SOUR {source}` | `:TINT:ARM:ESTOP:LAY2:SOUR?` | time interval stop arming, outer layer (immediate / external) | 4-103 |
| `:TOT:ARM:STAR:SLOP {slope}` | `:TOT:ARM:STAR:SLOP?` | external-arm edge that starts the totalize (positive / negative) | 4-104 |
| `:TOT:ARM:STAR:SOUR {source}` | `:TOT:ARM:STAR:SOUR?` | totalize start (immediate / external arm) | 4-105 |
| `:TOT:ARM:STOP:SLOP {slope}` | `:TOT:ARM:STOP:SLOP?` | external-arm edge that stops the totalize (positive / negative) | 4-105 |
| `:TOT:ARM:STOP:SOUR {source}` | `:TOT:ARM:STOP:SOUR?` | totalize stop (immediate / external / gate time) | 4-106 |
| `:TOT:ARM:STOP:TIM {s}` | `:TOT:ARM:STOP:TIM?` | totalize gate time (seconds) | 4-106 |

### Taking a reading

| Command | Query | What it does | Page |
|---|---|---|---|
| `:ABOR` |  | stop the measurement in progress | 4-4 |
|  | `:DATA?` | the raw result of the measurement just made | 4-80 |
|  | `:FETC:FREQ?` | the frequency reading just made (hertz) | 4-55 |
|  | `:FETC:MAX?` | the positive peak of the volt-peaks measurement just made (volts) | 4-55 |
|  | `:FETC:MIN?` | the negative peak of the volt-peaks measurement just made (volts) | 4-55 |
|  | `:FETC?` | the reading of the measurement just made | 4-40 |
| `:FORM {fmt}` | `:FORM?` | reading format (ASCII / binary) | 4-41 |
| `:INIT` |  | start one measurement (or one statistics block) | 4-46 |
| `:INIT:CONT {state}` | `:INIT:CONT?` | measure continuously (on = Run, off = Single) | 4-44 |
|  | `:READ:FREQ?` | measure the frequency and read it (hertz) | 4-57 |

### Statistics

| Command | Query | What it does | Page |
|---|---|---|---|
| `:CALC3:AVER {state}` | `:CALC3:AVER?` | statistics over a block of readings (on / off) | 4-21 |
|  | `:CALC3:AVER:ALL?` | mean, std dev, min and max over the block | 4-19 |
| `:CALC3:AVER:CLE` |  | clear the statistics (count back to zero) | 4-20 |
| `:CALC3:AVER:COUN {n}` | `:CALC3:AVER:COUN?` | readings the statistics are taken over | 4-20 |
|  | `:CALC3:AVER:COUN:CURR?` | readings the statistics hold so far | 4-21 |
| `:CALC3:AVER:TYPE {type}` | `:CALC3:AVER:TYPE?` | which statistic is read (mean / std dev / min / max) | 4-22 |
|  | `:CALC3:DATA?` | the chosen statistic over the block | 4-7 |
| `:TRIG:COUN:AUTO {state}` | `:TRIG:COUN:AUTO?` | one start takes the whole block of readings (on / off) | 4-121 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
| `*CLS` |  | clear the status registers and the error queue | 4-123 |
|  | `*ESR?` | event status register (reading it clears it) | 4-128 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 4-130 |
|  | `*OPC?` | wait for the commands before it to finish (answers 1) | 4-132 |
|  | `*OPT?` | installed options (their codes) | 4-134 |
| `*RST` |  | reset to the default setup | 4-137 |
|  | `*STB?` | status byte | 4-140 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 4-142 |
| `*WAI` |  | wait for the commands before it to finish before taking the next | 4-143 |
|  | `:CAL:COUN?` | how many times the unit has been calibrated (read only) | 4-26 |
|  | `:CAL:SEC:STAT?` | calibration secured? (1 = secured, 0 = not; read only) | 4-28 |
|  | `:MEM:NST?` | number of stored setup registers (read only) | 4-79 |
|  | `:STAT:OPER:COND?` | operation status now (measuring / idle, statistics being computed) | 4-107 |
|  | `:STAT:QUES:COND?` | questionable-data conditions now (bits set = automatic interpolator calibration off) | 4-111 |
|  | `:STAT:QUES?` | questionable-data events since last read (a calibration failed during a measurement) | 4-112 |
|  | `:SYST:ERR?` | next entry of the error queue (0 = no error) | 4-116 |
|  | `:SYST:VERS?` | SCPI version the instrument follows | 4-118 |
