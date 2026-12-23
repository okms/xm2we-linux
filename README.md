# XM2we · BLOOD CLI

Read an Endgame Gear XM2we through its USB receiver on Linux or Apple Silicon macOS.
The shared [BLOOD](https://github.com/anomalyco/blood) implementation handles
HID discovery, report validation, profile decoding and offline inspection.
The previous Linux Python tool is archived at [legacy/xm2we](legacy/xm2we).

## Build

Install Blood 0.0.19 with its matching standard library, Clang, Make and
HIDAPI. On macOS use Homebrew HIDAPI or pass `HIDAPI_SRC=/path/to/hidapi-0.16.0`
to Make. On Linux use the hidraw backend and the [udev rule](udev/70-xm2we.rules).
Allow Input Monitoring on macOS if prompted.

```sh
make check test all
build/xm2we battery
build/xm2we config
build/xm2we backup profile.txt
build/xm2we inspect profile.txt
```

Wake the mouse before reading the profile. The receiver can report the
last battery estimate even while the mouse sleeps. Use `watch` to print
updates every 30 seconds, `raw` for report bytes and `measure` to count
a single stroke. The CLI sends no configuration writes.

See the [HID protocol](PROTOCOL.md) and [profile decoding notes](docs/protocol-research.md).
The [research scripts](probe/README.md) include a separate EEPROM writer.
The project code is [MIT licensed](LICENSE).
