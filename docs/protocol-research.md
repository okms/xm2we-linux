# XM2we profile decoding, 23 December 2026

## Evidence

The subject was XM2we Configuration Software v1.0.
The extracted PE32 file `OemDrv.exe` has SHA-256
`dde6ea8721574414be693a1b3610b4fc3036ccb85342998860e7f0afd1af201b`.
Locations below are virtual addresses in that build. They describe Windows
software behavior. Firmware behavior needs separate measurement.

Two saved dumps from the same receiver, taken before and after opening the
editor, matched. Their text-file SHA-256 was
`0f5121a60ab02a1336001d9eff9ed1c8ef7122a1b5c60de8d1f353cb94e4e264`.
They establish one configuration, not two independent samples. This research
used no device writes. No installer, firmware updater or Windows code was run.

## Profile header

The read loop at 0x40F561 sets a byte budget of 0xB5 and a buffer origin at
ESP+0x3A0. It requests ten bytes at a time, so its last request includes padding.
The header dump call at 0x40F5D5 leaves four arguments on the stack. At
0x40F5DA the offset 0x3B2 therefore means 0x3B2 − 16 − 0x3A0 = **2**.
After cleanup, 0x40F5EA compares offset 0x3A4, or **4**. The previous
0x0E/0x10 interpretation was incorrect. This validator logs a warning and
continues. It checks count 1–8 and index ≤8, a weaker check than the profile
requires.

| Address | Backup pair | Meaning | Independent evidence |
|---|---|---|---|
| 00 | 02 53 | 500 Hz | Prior report timing and 0x40F82B |
| 02 | 01 54 | One enabled CPI stage | 0x40F996 and 0x40FB00 bound the CPI loop. 0x4116E5–0x411708 writes the count at 2. |
| 04 | 00 55 | Zero-based stage 0, displayed as 1 | 0x40F887 reads with eight bytes of outstanding arguments. 0x411735–0x411753 writes at 4. Import checks 0 ≤ index < model limit at 0x43F50D. |
| 06, 08 | 00 55 each | Unassigned meanings | The complement does not identify the function. |
| 0A | 01 54 | Lift-off choice 1 | 0x40F8A5 and 0x411775–0x411794 agree. The two-state UI produces 1 or 2 at 0x40931D. Default labels format ordinal + 1 in mm at 0x403E7D. |

The driver prints its previous stage global at 0x40F875 before replacing it.
The captured header resolves to slot 1 of 1. The four configured slots still
contain 1600, 800, 1600 and 3200 CPI. A stored preset need not be enabled.
The Blood decoder accepts only counts 1–4 for this model, requires both
complements and rejects an index outside the enabled count. Physical lift-off
height has not been measured.

## PAW3370 conversion

0x40FA41–0x40FA74 unpacks each axis independently. The two calls at
0x40FA8A and 0x40FAE4 enter the sensor-specific converter at 0x40CD00.
For each axis use the low nibble of M for X and the high nibble for Y.

    counter = raw + ((nibble & 12) << 6)
    step = [50, 100, 100, 200][nibble & 3]
    CPI = (counter + 1) * step

The PAW3370 branch at 0x40CD8E uses bit 1 for a 100 rather than 50 base
step, then doubles for bit 0. Upper bits extend the counter. Treating M as
one boolean for both axes gives incorrect mixed-axis readings.

The inverse path at 0x40CB23–0x40CB8C uses a zero nibble through 10,000
and nibble 2 through 19,000. The single-record packer at 0x451446–0x4514C4
places X low and Y high, consistent with the multi-record path at 0x45136C.
Higher branches in the generic converter are outside this model's INI range.

| X / Y CPI | X, Y, M, checksum in hex | Evidence |
|---|---|---|
| 1600 / 1600 | 1f 1f 00 17 | Captured slot 1 |
| 10000 / 10000 | c7 c7 00 c7 | Derived |
| 10100 / 10100 | 64 64 22 6b | Derived |
| 1600 / 19000 | 1f bd 20 59 | Derived and covered by tests |

The upper range is decoded only. The editor still prohibits writes to records
with nonzero multiplier bytes.

## Key matrix

The reader at 0x40FB63 uses a one-based matrix index to fetch a four-byte
record at 0x60 + 4 × (index − 1). The low three bytes form a little-endian
action value. The dispatch at 0x40F070, reverse mapping at 0x410290, and
label tables at 0x431791–0x432D67 and 0x44831E establish these mappings.
The fourth byte is the usual complement.

| First three bytes (hex) | Vendor meaning |
|---|---|
| 00 00 00 | Disabled |
| 01 01/02/04/08/10 00 | Left / right / middle / back / forward |
| 02 01/02/03 00 | CPI toggle / increase / decrease |
| 04 32 03 | Three-click special case |
| 04 xx yy | Fire key with two parameters. Their units remain unconfirmed. |
| 05 00 00 | Combination data via separate table |
| 06 xx yy | Macro reference |
| 07 00 00 | Polling rate switch |
| 08 00 00 | RGB on/off |
| 09 00 00 | Profile switch |
| 0a xx 00 | CPI lock with zero multiplier |

For example, 07 maps to vendor action AC at 0x40F13B. The menu binds AC to
string object 0x60D3A8 at 0x414DBC–0x414DD7, populated from tc_reportsw at
0x432B6E. The inverse table at 0x410400 maps AC back to 07. This agrees with
the earlier hardware timing experiment. Record 6 is 07 00 00 4e. Records 10
and 11 encode CPI + and −. These are storage positions, not proof of extra
physical switches. Likewise the RGB action does not establish RGB hardware.
The Windows configuration swaps the matrix indexes for side buttons 4 and 5.
The CLI reports raw record order.

## Other settings

| Address | Raw | Vendor interpretation | Reader / writer |
|---|---|---|---|
| A9 | 03 | Debounce, 3 ms | 40F922 / 41183E |
| AB | 00 | Boolean, purpose unresolved | 40F98A / unconfirmed |
| AD | 06 | Sleep value 60 after multiplication by 10 | 40F93E / 411882 |
| AF | 00 | FixLine, likely angle snapping | 40F8F9 / 4117B6 |
| B1 | 00 | Ripple control | 40F8CF / 4117FA |
| B3 | 01 | Turn off light while moving | 40F95C / 4118FD |

The sleep value is not a measurement of the roughly four-second idle interval
after which the mouse stops answering EEPROM requests. The two may represent
different power states. Some feature reads are conditional on model flags.

## Reproduction and remaining tests

Run `build/xm2we inspect FILE` on a CLI backup or editor backup. It accepts
the twelve base rows and optional eight extended rows. It never opens a HID
device. The Linux and native Apple Silicon reports from the same dump matched.
Run `make check test all` for checksum, axis, action, active-stage and parser tests.

The most informative future hardware comparisons would be one change at a
time in the Windows app, with paired dumps before and after. Compare stage
count and index separately, then lift-off choices, then a mixed-axis CPI above
10,000. Independently measure motion, lift-off and report intervals. No such
changes were performed here.
