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

## Config model (from installer `app/Cfg.ini`)
    DPIRANGE = 50..10000 step 50, then 10100..19000 step 100
    DM=4 DPI stages, defaults 400/800/1600/3200
    KM=12 button slots; entries look like  K1_1 = 0x01,0x11,0x00,0x01
                                           (type, code, modifier, index)

## Tool

`xm2we` in this repo — `battery` | `raw` | `watch`.
Access without root via `udev/70-xm2we.rules` (`TAG+="uaccess"`).
`probe/` holds the scripts used to work this out.
