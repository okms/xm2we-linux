# Endgame Gear XM2we — vendor HID protocol (reverse-engineered)

Source: static analysis of `XM2we_Configuration_Software_Setup_v1.0.exe` (Inno Setup →
`app/OemDrv.exe`, MFC/PE32) plus live probing on Linux. No prior public Linux work existed.

## Device
| | |
|---|---|
| Receiver (2.4 GHz dongle) | USB `3367:1961` |
| Mouse in wired mode | USB `3367:1960` |
| Sensor / MCU | PixArt PAW3370 / CompX CX52850 |
| Battery | 410 mAh, **no fuel-gauge IC** → percent is a coarse voltage estimate |

The dongle exposes two HID interfaces. Commands live on interface 1, identified by the
collection with **usage page `0xFF02`, usage `0x02`, feature length `0x11` (17)** — that is
feature report ID `0x08`. (The vendor app locates it exactly this way.)

## Framing
Command  — `HIDIOCSFEATURE` / `HidD_SetFeature`, report `0x08`, 17 bytes:

    [0]=0x08  [1]=opcode  [2..15]=payload  [16]=checksum

Reply — arrives as **input report `0x09`** on the same hidraw node, 17 bytes:

    [0]=0x09  [1]=opcode echo  [5]=data length  [6..]=data  [16]=checksum

**Checksum** (both directions): `(0x55 - sum(bytes[0..15])) & 0xFF`.
Equivalently a reply is valid when `sum(all 17 bytes) & 0xFF == 0x55`.

## Opcodes
Getters (payload all zero — safe to send):

| Op | Reply data | Meaning |
|----|-----------|---------|
| `0x03` | `[1]` | handshake / link up. `0` = mouse offline |
| `0x04` | `[pct, chg]` | **battery**: percent 0–100, charging flag |
| `0x0F` | `[1]` | current profile |

Both `0x04` data bytes are confirmed on hardware: inserting a USB-C charging cable flips
`data[1]` from `0` to `1` while `data[0]` keeps reporting the percentage. The mouse remains on
the 2.4 GHz link while charging (no `3367:1960` wired device enumerates), but the link drops
briefly at the moment of insertion — during which `0x03` reads `0` while `0x04` still returns
good data. Read the battery before consulting the link, not after.

The vendor app validates the `0x04` percent with `cmp $0x64; ja` (reject > 100) — this is
what confirms byte[6] is a percentage.

Setters (NOT yet exercised — these WRITE config, verify before use):

| Op | Payload | Likely meaning |
|----|---------|----------------|
| `0x07` | key descriptor block | button remap |
| `0x08` | 16-bit **big-endian** at payload[2..3], flag at [4] | CPI/DPI |
| `0x10` | flag at payload[4] | profile select |

## EEPROM

`0x08` reads and `0x07` writes the config EEPROM (named by the binary's own debug strings:
`ReadROM Failed at %d: nAddr=0x%x`, `WriteEEPROM( Addr=0x%x )`). Read frame:

    [1]=0x08  [3..4]=address, big-endian  [5]=byte count (max 10)

The reply echoes the address in `[3..4]`, the count in `[5]`, and the data from `[6]`.
Ten bytes is the ceiling — data must fit between `[6]` and the checksum at `[16]`.

**The mouse must be awake.** EEPROM commands need a real round-trip to the mouse, which sleeps
after roughly 4 seconds of inactivity; requests sent while it sleeps are simply not answered.
`0x03`/`0x04` (link, battery) keep answering regardless, so the receiver evidently caches those.
Correlating reads against mouse activity shows a clean split: every failure falls in an idle
window, every read during or within ~4 s of movement succeeds. Retry until it wakes.

Map, taken verbatim from the vendor binary's trace strings:

| Range | Contents |
|---|---|
| `0x00-0x0B` | header — current CPI stage (one-hot), profile |
| `0x0C-0x2B` | **CPI**, 8 records of `[x, y, mul, crc]` |
| `0x2C-0x4B` | CPI indicator colour, 8 records of `[r, g, b, crc]` |
| `0x4C-0x53` | CPI LED effect |
| `0x60-0x9F` | **KeyMatrix**, 16 records of `[type, code, param, crc]` |
| `0xA0-0xB4` | LOD, debounce, report rate |
| `0x100+`    | combo/macro key data (`ff` when unused) |

**Header `0x00` is the POLLING RATE**, not the CPI stage. It is a one-hot mask and
`rate = 1000 // mask`:

| mask | blinks | rate |
|---|---|---|
| `0x08` | 1 | 125 Hz |
| `0x04` | 2 | 250 Hz |
| `0x02` | 3 | 500 Hz |
| `0x01` | 4 | 1000 Hz |

Verified by measuring HID report timing (`probe/polling_rate.py`): the field read `0x04` while
reports arrived every 4.00 ms (250 Hz); one press of the mouse's button moved it to `0x02` and
the reports switched to exactly 2.00 ms (500 Hz).

**The button on the mouse cycles polling rate. It does not change the CPI stage.** This matters
because the blink count is easily mistaken for a CPI stage indicator - it is not, and reading it
as one produces a chain of false conclusions about CPI (see the git history of this file).

The `mul` byte packs the CPI high bits and the multipliers, it is not a plain flag:

    X_hw = ((M & 0x0C) << 6) | x      mulX = M & 0x03
    Y_hw = ((M & 0xC0) << 2) | y      mulY = (M >> 4) & 0x03

**CPI** = `(x + 1) * 50`, or `* 100` when `mul` is set — matching `DPIRANGE` in `Cfg.ini`
(50-10000 step 50, then 10100-19000 step 100). **Confirmed by measurement**: a slot storing
`0x1f` predicts 1600 cpi, and counting raw sensor counts over a ruler-measured stroke gave
1580 — a 1.2% error, i.e. freehand tolerance.

Three things agree on this encoding: it reproduces `DPIRANGE`; the untouched slots on real
hardware (`0f`, `1f`, `3f`) map exactly onto the vendor's documented factory defaults
(800/1600/3200, with 400 = `07`); and the one slot the owner had changed decoded to the value
they said they set.

### Writing CPI (opcode 0x07)

Same frame as the read, plus data:

    [1]=0x07  [2]=0  [3..4]=address BE16  [5]=length  [6..]=data

Confirmed end to end on hardware: writing `07 07 00 47` (400 cpi) to `0x0C` is acknowledged,
reads back byte-identical, survives a power cycle, and **changes the pointer speed immediately**
- no apply step, no power cycle needed. There is no separate commit opcode: the vendor's own
"Set DPI" routine is its `WriteEEPROM` function and nothing more.

**CPI slot 1 (`0x0C`) is the CPI in use** - writing it changes pointer speed immediately, with
no apply step and no power cycle. Writing slots 2-4 has no observable effect, but note this was
only ever tested while cycling the *polling rate* button, which never changes the CPI stage. The
vendor UI exposes a "CPI Stages" count of 1-4; if that is set to 1, slots 2-4 are simply unused.
Whether they can be reached from Linux, and where the stage count is stored, is unresolved.

**The selected stage does not choose the record.** On the hardware tested, the
stage bitmask cycled correctly through all four stages while the *applied* CPI stayed constant
at the slot-1 value — measured as ~6800-7000 counts for an identical stroke at every stage, with
no 2x or 4x step, even though slots 2 and 4 store 800 and 3200. So the stored table is decoded
correctly, but which entry the firmware applies is not yet understood. Do not assume the
selected stage's entry is live; measure it.

A related unknown: the vendor's own validator requires EEPROM `0x0E` in 1..8 and `0x10` <= 8,
and on this hardware they read `0x00` and `0x0f`, which would trip its `!!!!Error: wrong dpi
data` path. That may be the same puzzle seen from the other side.

For key records, `type 0x01` is a mouse button and `code` is a bitmask:
`0x01` left, `0x02` right, `0x04` middle, `0x08` back, `0x10` forward. Other types
(`0x02`, `0x04`, `0x07`, `0x08`) are not yet decoded.

## Config model (from installer `app/Cfg.ini`)
    DPIRANGE = 50..10000 step 50, then 10100..19000 step 100
    DM=4 DPI stages, defaults 400/800/1600/3200
    KM=12 button slots; entries look like  K1_1 = 0x01,0x11,0x00,0x01
                                           (type, code, modifier, index)

## Tool

`xm2we` in this repo — `battery` | `raw` | `watch`.
Access without root via `udev/70-xm2we.rules` (`TAG+="uaccess"`).
`probe/` holds the scripts used to work this out.
