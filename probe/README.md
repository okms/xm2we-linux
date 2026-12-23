# Probe scripts

Throwaway tools from the reverse-engineering session, kept for anyone continuing the work
(see the unimplemented opcodes in [../PROTOCOL.md](../PROTOCOL.md)).

Unlike the app, **some scripts hardcode `/dev/hidraw9`** — check yours first:

```sh
grep -l 3367 /sys/class/hidraw/hidraw*/device/uevent
```

| Script | Purpose |
|---|---|
| `hidtool.py` | minimal `HIDIOCGFEATURE` / `HIDIOCSFEATURE` wrappers, no dependencies |
| `xm2.py`     | frame/checksum/query helpers — the core protocol logic |
| `sweep.py`   | read-only sweep of all 256 feature report IDs |
| `len.py`     | determine true feature report lengths |
| `listen.py`  | passively dump input reports |
| `probe03.py` | send the vendor handshake and capture the reply |
| `poll04.py`  | poll the battery opcode |
| `poll6.py`, `watch6.py` | watch feature report `0x06` for changes |

The scripts listed above do not write configuration. The separate `ee_write.py` can change EEPROM. Back up the device before using it.
