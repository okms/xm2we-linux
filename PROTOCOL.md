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

**Current CPI stage** (header `0x00`) is a **one-hot bitmask, MSB first**: `0x08` = stage 1,
`0x04` = 2, `0x02` = 3, `0x01` = 4 — so `stage = 5 - v.bit_length()`. Confirmed against the
mouse's own DPI-button blink count for all four stages. It is *not* a plain index; reading it
as one gets the stage order exactly backwards.

The `mul` byte packs the CPI high bits and the multipliers, it is not a plain flag:

    X_hw = ((M & 0x0C) << 6) | x      mulX = M & 0x03
    Y_hw = ((M & 0xC0) << 2) | y      mulY = (M >> 4) & 0x03

**The CPI value encoding is NOT yet solved.** The obvious reading — `(x + 1) * 50`, matching
`DPIRANGE` in `Cfg.ini` (50-10000 step 50, then 10100-19000 step 100) — is **contradicted by
measurement**. On a mouse whose four stages were all set to the same CPI, the records read

    stage 1: 1f 1f 00 17     stage 3: 1f 1f 00 17
    stage 2: 0f 0f 00 37     stage 4: 3f 3f 00 d7

which that formula would make 1600 / 800 / 1600 / 3200. Counting raw sensor counts over an
identical physical stroke at each stage gave ~6800, ~6800, ~6950, ~6930 — **the same CPI on all
four**, with no 2x or 4x step. So these bytes are not the active per-stage CPI, or the mapping
from stage to record is not the identity.

Note the checksums all validate. That only confirms the *record boundaries*; it says nothing
about field meaning. A corroborating hint: the vendor's own validator requires EEPROM `0x0E`
to be in 1..8 and `0x10` to be <= 8, and on this hardware they read `0x00` and `0x0f`, which
would trip its `!!!!Error: wrong dpi data` path. Something about this region is not what the
`GetProfile (0x0C~0x2B) (DPI)` trace string suggests.

**Records carry the same `0x55 - sum` checksum as the wire frames.** A CPI record checks as
`crc == (0x55 - x - y - mul) & 0xFF`; scalars elsewhere are stored as a value immediately
followed by its `0x55` complement. Verified against real hardware for every record read.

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
