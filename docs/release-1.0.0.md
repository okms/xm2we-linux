# XM2we 1.0.0 · From battery reader to desktop editor

The original Linux battery reader now has a desktop interface on macOS and Linux. The app is written in **BLOOD**, from the USB protocol and profile decoder to the two configuration screens.

Open the Endgame Gear icon to check the battery, charging status, CPI, polling rate and debounce. Choose **Configuration…** to edit the four CPI presets, set lift-off distance, adjust polling or remap standard buttons. The app backs up the profile before writing and checks each changed record afterward.

## Choose your download

- **Apple Silicon Mac** — Download `XM2we-1.0.0-macOS-arm64.zip`, unzip it and move XM2we into Applications. Requires macOS 15 or later. The app is Developer ID signed but has not been notarized. Gatekeeper may block it. Allow Input Monitoring if macOS asks, then relaunch.
- **Linux x86-64** — Download `XM2we-1.0.0-Linux-x86_64.tar.gz` and keep its directories together. The archive includes wgpu-native and the udev rule. Follow the [Linux setup instructions](https://github.com/okms/xm2we-linux/tree/v1.0.0#linux--x86-64) for system libraries and device access.

Both downloads include all required artwork. You do not need the Windows installer or Python. The SHA256SUMS file covers both archives.

## Before you edit

Move the mouse to wake it and select **Refresh** if you see preview mode. **Apply** followed by **Confirm** changes the mouse's persistent settings. Slot 1 CPI changes have been verified on hardware. Other writes are experimental. Revert only discards pending edits.

In a [30-minute Mac idle test](https://github.com/okms/xm2we-linux/blob/v1.0.0/docs/performance.md), the menu ended at 13.8 MiB and averaged 0.08% of one CPU core. With the editor open, the two processes ended at 61.3 MiB and averaged 0.17%.

## Screenshots

![CPI settings](https://raw.githubusercontent.com/okms/xm2we-linux/v1.0.0/docs/screenshots/cpi.png)

![Button assignments](https://raw.githubusercontent.com/okms/xm2we-linux/v1.0.0/docs/screenshots/keys.png)
