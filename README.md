# xm2we-linux

Read the **battery level** — and the rest of the configuration — of an
[Endgame Gear XM2we](https://endgamegear.com/products/xm2we-wireless-gaming-mouse) wireless
mouse on Linux, over its 2.4 GHz dongle.

The XM2we has no Linux support: libratbag, Piper and Solaar all have no Endgame Gear entry,
and the vendor ships a Windows-only configuration tool. This is a small, dependency-free
Python script that speaks the mouse's vendor HID protocol directly.

```console
$ xm2we battery
XM2we  [###################.] 95%
```

## Install

Requires Python 3 and nothing else.

```sh
install -m755 xm2we ~/.local/bin/xm2we

# optional: talk to the mouse without root
sudo cp udev/70-xm2we.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules && sudo udevadm trigger --subsystem-match=hidraw
```

Without the udev rule the tool needs `sudo`, because it opens the receiver's `hidraw` node.

## Usage

| Command | Description |
|---|---|
| `xm2we battery` | battery percentage, with a charging indicator |
| `xm2we watch`   | poll every 30 s, one line per reading |
| `xm2we raw`     | dump the raw reply to each known getter opcode |
| `xm2we config`  | decode the on-mouse config: polling rate, CPI table, debounce, button map |
| `xm2we backup F` | dump the raw config EEPROM to a file |
| `xm2we measure` | count movement over one stroke, to check the CPI decode against reality |

`probe/polling_rate.py` measures the true polling rate from HID report timing.

The receiver's `hidraw` node is found automatically by USB id **and** by matching the vendor
collection in the HID report descriptor, so it does not care which `/dev/hidrawN` number the
kernel assigned this boot.

## Accuracy

The XM2we has **no fuel-gauge IC** — the percentage is derived from battery voltage. Expect it
to sit at 100% for a long time and then move in jumps. This is a property of the hardware, not
of this tool; the vendor's own software is no better.

## Protocol

Commands are HID **feature report `0x08`**; replies arrive as **input report `0x09`** on the
interface exposing vendor usage page `0xFF02` / usage `0x02`.

```
out: [0]=0x08  [1]=opcode  [2..15]=payload  [16]=checksum
in:  [0]=0x09  [1]=opcode  [5]=data_len     [6..]=data
checksum = (0x55 - sum(bytes[0..15])) & 0xFF
```

Opcode `0x04` returns `[percent, charging]`; `0x08` reads and `0x07` writes the config EEPROM.
See [PROTOCOL.md](PROTOCOL.md) for the full findings, including what remains unsolved.

## Status

Battery reading works and is verified on real hardware, charging included.

- [x] battery percentage (opcode `0x04`, data byte 0)
- [x] charging flag — data byte 1 goes to `1` on cable insert
- [x] offline detection — `0x03` data byte goes to `0`
- [x] reading the config EEPROM (opcode `0x08`), CPI table, debounce, button map
- [x] CPI encoding `(x+1)*50` — confirmed against a ruler-measured stroke (predicted 1600, measured 1580)
- [x] polling rate — header `0x00`, one-hot mask, verified by measuring report timing
- [x] **writing CPI** — write slot 1 (EEPROM `0x0C`) and it takes effect immediately
- [ ] CPI stages 2-4 — slot 1 is what's in use; the "CPI Stages" count field has not been found
- [ ] setting polling rate from Linux (the field is identified, writing it is untested)
- [ ] button remapping — only `type 0x01` (plain mouse buttons) is decoded

**The mouse sleeps after ~4 s idle**, and reading the config needs a real round-trip to it, so
`config`/`backup` wait for it to wake and will tell you to move the mouse if it stays asleep.
`battery` is unaffected — the receiver answers that from cache even while the mouse sleeps.

The `xm2we` tool itself is **read-only**. Writing lives separately in `probe/ee_write.py`,
which refuses addresses outside the config region, reads the target first and verifies by
reading back. Take a `backup` before using it.

**While charging** the mouse stays on the 2.4 GHz link — it does not switch to wired mode, and
no `3367:1960` device appears. Plugging the cable in does cause a brief link drop before it
re-associates, so `xm2we battery` deliberately reads the battery *before* checking the link;
otherwise it would report "offline" at the exact moment you plug in.

Reports from other XM2we units are welcome.

## How this was worked out

The protocol was recovered by disassembling the vendor's Windows configuration tool to find the
framing and opcodes, then confirming every step against real hardware. The decisive detail for
battery: the vendor binary bounds-checks the `0x04` value with `cmp $0x64; ja` — it rejects
anything above 100, which identifies that byte as a percentage rather than a guess.

Several readings that looked well-supported by the disassembly turned out to be wrong, and only
physical measurement caught them — most importantly that the mouse's button cycles **polling
rate**, not the CPI stage, which had quietly invalidated a whole line of CPI experiments. Stored
checksums validating proves the record *boundaries* are right and nothing about what the fields
mean. The git history keeps those corrections rather than tidying them away.

`probe/` holds the throwaway scripts used during that investigation, kept because they are
useful for anyone extending this to the unimplemented opcodes.

**No vendor files are redistributed here.** The installer, the extracted application and its
disassembly are deliberately excluded (see `.gitignore`); reproduce them from the vendor's own
[download page](https://endgamegear.com/pages/xm2we-downloads) if you want to continue the work.
This is interoperability documentation, not a copy of anyone's software.

## License

MIT — see [LICENSE](LICENSE).
