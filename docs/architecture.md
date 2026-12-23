# XM2we configuration editor

## Evidence and scope

The supplied Inno Setup package was `XM2we_Configuration_Software_Setup_v1.0.exe`,
SHA-256 `3c0fdd3e6b7e567889fe3bb94ab90e58db387f4a02affb27fdb60bf6666a313c`.
The separate firmware updater was left untouched. [Windows findings](windows.md)
describes the extracted options, labels and pixel geometry. [Asset catalog](assets.md)
lists each application file and checksum. The per-user `localappdata/JM03/lang.ini`
is outside the catalog's 79-file app tree.

The Windows executable was never launched for this port. The design reproduces the
two inferred XM2we pages using the actual PNGs at native resolution. The title
bar, text layout, hit regions, dialogs, and ordering of dynamic controls are
reconstructions. The opaque skin file was not decoded. We cannot claim pixel
parity with a running Windows session. English is implemented. The Chinese
resources were inventoried only.

| Area | BLOOD implementation | Evidence and boundary |
|---|---|---|
| Desktop | macOS status item, Linux AppIndicator, Configuration launcher, battery and read-only summary | Original desktop integration retained. One interactive editor per user holds an advisory lock on `~/.xm2we/editor.lock`. A second launch signals it through `~/.xm2we/focus`. Captures bypass the lock. |
| Key Settings | Six diagram targets, raw record details, action chooser for standard records 2–5 | Record 1 is protected. The sixth action (polling rate switch) and non-mouse records stay read-only. Side-button numbering is inferred from record order. The INI swaps the last indexes of keys 4 and 5, so physical placement needs testing. |
| CPI Settings | Four slots, one linked CPI slider per stage, numeric entry, stage colours, 125/250/500/1000 Hz radio choices, debounce and 1/2 mm lift-off distance | 50–10,000 CPI in 50-count steps for zero multiplier records. The upper 10,100–19,000 range is decoded but needs physical verification. The 2–12 ms debounce editor range is a conservative choice. |
| Device options | Slot 1 CPI is known to affect sensitivity. Slots 2–4 are stored presets. | No guessed stage-count, lighting, system settings, macro, firmware or factory-reset writes. The original Windows package contains unused macro and lighting assets. They are omitted from this build. |
| Dialogs | Help, discard pending edits, confirm changes, offline preview and write status | Revert restores the loaded snapshot. Apply explicitly asks for confirmation, unlike the Windows ApplyNow default. |

## Execution and data flow

1. The Makefile stages the shared Blood package and one platform adapter. The
   adapters create a tray item through GTK/AppIndicator or AppKit. Configuration
   launches the same executable with the literal `settings` argument via GLib or
   NSTask. The menu remains available while the editor runs.
2. `src/window.blood` opens a Blood UI window with 1020 × 700 content and
   handles typed host events in sixteenths of a point. Native window controls
   handle minimization. `src/canvas.blood` uses the Blood image package to decode
   PNGs once per window, caches texture IDs, and submits images and text runs
   through `ui.WindowHost.present_frame`. Popups use the overlay layer.
   The macOS build converts the extracted 96 px icon to ICNS.
3. `src/screens.blood` composes skin layers, labels, radios, sliders, confirmation
   and power icons. Select a tab or press Tab. Click the CPI number, type a
   multiple of 50 and press Enter. Escape cancels typing or dismisses a dialog.
   The CPI tab checks the rate every second and the menu every two seconds
   while connected. Other menu readings refresh every 30 seconds.
4. `src/editor.blood` separates original bytes from editable bytes. Opening and
   refreshing query battery, link and EEPROM bytes 0x00–0xbf in chunks of at most
   ten. The preview is clearly marked when a full read is unavailable. Only a
   complete read enables writes. Offline edits are temporary.
5. `src/hid.blood` discovers the HID collection and validates report size, ID,
   checksum, opcode and read address/length. See [protocol](../PROTOCOL.md).
   No Windows driver, vendor DLL or Python interpreter is loaded.

## Idle behavior

The menu and editor are separate processes. Each owns a nonexclusive
receiver handle for its polling loop. The menu retains its handle after a
successful settings read. The editor reuses its polling handle on the CPI tab,
releasing it on tab change, manual refresh or Apply. Full editor refreshes
and verified writes still open their own short-lived handles. Failed rate
reads release the polling handle so the next attempt can rediscover the
receiver. A sleeping mouse can therefore cause fresh discovery on retries.

AppKit temporary objects are drained at the end of each loop iteration.
The Mac tray waits for an event until the next scheduled read. Linux pumps
GTK at most 200 ms apart while idle. Pending HID replies use a 15 ms timer.
The editor submits a paint frame with the animation bit clear, allowing
Blood UI to pause its display link. A settings change, resize, focus request
or user interaction can trigger a fresh paint.

## Write protocol

Apply and Confirm compare each changed record with a fresh device read, reject
unsupported shapes or bad checksums, and save the 192 original bytes in
`~/XM2we Backups/settings-<timestamp>.txt`. This is a record of the editor's
original snapshot. The separate CLI backup covers 320 bytes. Neither is an
automatic restore tool.

The allowlist contains 0x00, 0x0a (only valid 1 or 2 mm pairs), 0x0c/10/14/18, 0x64/68/6c/70, and 0xa9.
Each changed record gets a single write attempt followed by byte-for-byte
readback. The write acknowledgment alone cannot mark a change successful.
The device offers no transaction spanning multiple writes. A failure may leave
some edits applied. The editor invalidates the snapshot on a failed readback.
Wake and refresh before retrying. Do not use two editors concurrently.

Prior experiments verified slot 1 CPI writes only. This port was tested with
read-only hardware queries, simulated editor interactions and packet tests.
No mouse configuration was written during development of this editor.

## Reproduction and packaging

Use the build commands in [README](../README.md). The application stages
the artwork from [assets](../assets/NOTICE.md). Building the editor requires
no installer or Windows software.

The Mac package uses the Blood UI Metal host and system frameworks. The
release build links HIDAPI 0.16.0 statically. Only the 31 referenced skin
images, the tray PNG and the converted app icon are packaged. Sign the final bundle after
stripping. Developer ID signing and notarization are separate.

Blood 0.0.19 rejects its Linux UI host's ELF assembly directives when compiling
external packages. `platform/linux.mk` stages the packages verified against
`src/package.lock` as a local workspace. It builds the five upstream Linux host
translation units unchanged into a static archive and links wgpu-native v29
dynamically. The package cache remains unchanged. Linux runs the logic tests
in Blood's VM and exercises the native renderer in the release executable.
The Mac runs native tests.

## Checks

- `make check test all` checks the selected adapter and shared logic.
- From the build directory, `./xm2we settings --snapshot`
  writes two offline PNGs without opening the receiver.
- `./xm2we settings --capture /absolute/existing/directory` renders both tabs
  after a read attempt. The footer distinguishes live readings from preview.
  Both commands overwrite `keys.png` and `cpi.png` in the target directory.
- Hardware acceptance still needs individual physical tests for remapping,
  alternate slots, debounce and polling rate. Readback confirms storage only.

### Hardware checks

On an Apple Silicon Mac with the mouse awake, both pages reported live data.
The active stage was 1 of 1 at 1600 CPI, polling was 500 Hz, debounce was
3 ms and the reported lift-off choice was 1 mm. A sleeping mouse returned a
last-known battery reading. Capturing the tabs did not change the configuration.
