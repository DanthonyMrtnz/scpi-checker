---
name: Tektronix AFG3000 Series
maker: Tektronix
family: AFG3000
models: AFG3011, AFG3101, AFG3102, AFG3251, AFG3252
verified_on: AFG3102
firmware: 3.2.3
date: 2026-11-23
status: verified
manual: AFG3000 Series Programmer Manual
manual_number: 077-0743-02
commands: 36
---

# Tektronix AFG3000 Series

## Verified on

| Model | Firmware | Date | Connection |
|---|---|---|---|
| AFG3102 | 3.2.3 | 2026-11-23 | LAN |

The other models listed above have not been tried. In theory the same commands work on them, but there can be differences: see [Models that have not been tried](../../../README.md#models-that-have-not-been-tried).

## Commands

Pages are from the AFG3000 Series Programmer Manual, 077-0743-02. The same list as a spreadsheet: [commands.csv](commands.csv).

### Reference clock

| Command | Query | What it does | Page |
|---|---|---|---|
| `SOUR:ROSC:SOUR {source}` | `SOUR:ROSC:SOUR?` | reference clock (internal / external) | 2-75 |

### Output

| Command | Query | What it does | Page |
|---|---|---|---|
| `OUTP{ch}:IMP {z}` | `OUTP{ch}:IMP?` | load impedance the output is set for (ohms) | 2-36 |
| `OUTP{ch}:POL {polarity}` | `OUTP{ch}:POL?` | output polarity (normal / inverted) | 2-37 |
| `OUTP{ch}:STAT OFF` |  | output (on / off) | 2-37 |
| `OUTP{ch}:STAT {state}` | `OUTP{ch}:STAT?` | output (on / off) | 2-37 |

### Source

| Command | Query | What it does | Page |
|---|---|---|---|
| `SOUR1:FREQ:CONC:STAT {state}` | `SOUR1:FREQ:CONC:STAT?` | copy channel 1's frequency to the other channel (on / off) | 2-52 |
| `SOUR1:VOLT:CONC:STAT {state}` | `SOUR1:VOLT:CONC:STAT?` | copy channel 1's level to the other channel (on / off) | 2-78 |
|  | `SOUR{ch}:AM:STAT?` | amplitude modulation (on / off) | 2-44 |
|  | `SOUR{ch}:BURS:STAT?` | burst mode (on / off) | 2-46 |
|  | `SOUR{ch}:FM:STAT?` | frequency modulation (on / off) | 2-51 |
| `SOUR{ch}:FREQ:FIX {hz}` | `SOUR{ch}:FREQ:FIX?` | output frequency (hertz) | 2-53 |
|  | `SOUR{ch}:FREQ:MODE?` | frequency mode (fixed / sweep) | 2-53 |
|  | `SOUR{ch}:FSK:STAT?` | frequency-shift keying (on / off) | 2-58 |
| `SOUR{ch}:FUNC:SHAP {shape}` | `SOUR{ch}:FUNC:SHAP?` | output waveform shape (sine, square, pulse and so on) | 2-59 |
|  | `SOUR{ch}:PM:STAT?` | phase modulation (on / off) | 2-65 |
|  | `SOUR{ch}:PULS:DCYC?` | pulse duty cycle (percent) | 2-66 |
|  | `SOUR{ch}:PULS:PER?` | pulse period (seconds) | 2-68 |
|  | `SOUR{ch}:PULS:WIDT?` | pulse width (seconds) | 2-70 |
|  | `SOUR{ch}:PWM:STAT?` | pulse-width modulation (on / off) | 2-73 |
| `SOUR{ch}:VOLT:LEV:IMM:AMPL {a}` | `SOUR{ch}:VOLT:LEV:IMM:AMPL?` | output amplitude | 2-81 |
|  | `SOUR{ch}:VOLT:LEV:IMM:HIGH?` | high level of the output (volts) | 2-79 |
|  | `SOUR{ch}:VOLT:LEV:IMM:LOW?` | low level of the output (volts) | 2-80 |
| `SOUR{ch}:VOLT:LEV:IMM:OFFS {v}` | `SOUR{ch}:VOLT:LEV:IMM:OFFS?` | output DC offset (volts) | 2-80 |
|  | `SOUR{ch}:VOLT:LIM:HIGH?` | upper limit the output level is held to (volts) | 2-82 |
|  | `SOUR{ch}:VOLT:LIM:LOW?` | lower limit the output level is held to (volts) | 2-82 |
| `SOUR{ch}:VOLT:UNIT {unit}` | `SOUR{ch}:VOLT:UNIT?` | unit of the output amplitude (Vpp / Vrms / dBm) | 2-83 |

### System

| Command | Query | What it does | Page |
|---|---|---|---|
| `*CLS` |  | clear the status registers and the error queue | 2-21 |
|  | `*ESR?` | event status register (reading it clears it) | 2-27 |
|  | `*IDN?` | identity: maker, model, serial, firmware | 2-28 |
|  | `*OPC?` | wait for the commands before it to finish (answers 1) | 2-35 |
|  | `*OPT?` | installed options (their codes) | 2-36 |
| `*RST` |  | reset to the default setup | 2-40 |
|  | `*STB?` | status byte | 2-88 |
|  | `*TST?` | self test (0 = no fault found; on some scopes it checks only the remote interface, or always answers 0) | 2-104 |
|  | `DIAG?` | run the self-diagnostics and return the result | 2-22 |
|  | `SYST:ERR?` | next entry of the error queue (0 = no error) | 2-89 |
