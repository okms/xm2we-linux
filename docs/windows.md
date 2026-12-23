# XM2we Windows configuration software — static UI notes

Scope: static inspection of the locally extracted installer payload in
`ext/app/` and the extracted per-user file in `ext/localappdata/JM03/lang.ini`,
cross-referenced with `PROTOCOL.md`. The initial inventory used the resources alone. Later static analysis checked the axis and tray settings. No executable was
executed and no Windows binary
is reproduced here.

**Evidence convention.** “Observed” means read directly from the extracted
files (file formats, UTF-16 text, INI keys, or PNG pixels). “Inferred” means a
reasonable reading of names/flags/assets that was not confirmed by running the
GUI. “Unknown” means the supplied files do not determine it. All image
coordinates below are 0-based pixels from the top-left of the named asset.
Rectangles are inclusive `x1..x2, y1..y2`, followed by `width x height`.

## 1. Extracted payload and architecture

Observed files:

| Path | Observed properties |
|---|---|
| `ext/XM2we_Configuration_Software_Setup_v1.0.exe` | PE32 GUI, Intel 386, 9 sections (outer installer; per `PROTOCOL.md`, Inno Setup) |
| `ext/app/OemDrv.exe` | PE32 GUI, Intel 386, 5 sections, 2,211,328 bytes; per `PROTOCOL.md`, MFC/PE32 configuration application |
| `ext/app/InitSetup.dll`, `ext/app/uninstall.dll` | PE32 DLL, Intel 386, 5 sections each; installer helper/uninstaller names, exact roles unknown |
| `ext/app/appico.ico` | 1 icon, 96x96, 32-bit |
| `ext/app/Cfg.ini` | UTF-16LE with BOM, CRLF, 3,132 bytes; global `[OPT]` and device block `[DEV_1]` |
| `ext/app/en/text.xml`, `ext/app/sc/text.xml` | UTF-16 XML, 178 `config` string entries each |
| `ext/app/skins/*` | 1020x700 page art, controls, dialogs, status icons; `mak.skn` is a 520-byte opaque binary blob (entropy ≈7.56 bits/byte, no readable strings) |
| `ext/localappdata/JM03/lang.ini` | ASCII/CRLF, `[OPT] LangIndex=1`; `Cfg.ini` has `Appdir=JM03`, `Lang1=English,en`, `Lang2=简体中文,sc`, so index 1 selects English |

Observed architecture:

- Configuration is file/data driven: `OemDrv.exe` sits beside `Cfg.ini`, a
  `skins/` directory, and language directories selected by `Lang1/Lang2`.
  `Cfg.ini` names the window title (`XM2we Configuration Software`), theme
  colours, language list, device matching IDs, UI feature flags, default device
  profile, macro-list rectangles, LED presets, and skin/parameter values.
- `[OPT]` contains application-wide options; `[DEV_1]` contains the XM2we device
  profile (`CID=0x35`, `MID=0x01`, `Sensor=0x3370`).
- The device-facing protocol is independently documented in `PROTOCOL.md`:
  vendor HID collection usage page `0xFF02` / usage `0x02`, feature report
  `0x08`, input reply `0x09`, opcodes for link/battery/EEPROM read/write.
  That document explicitly warns that the GUI displays its configured defaults
  when it has **not** connected to a mouse; those defaults are not proof of the
  device's current EEPROM state.

## 2. Shared window chrome and palette

Observed from skins:

- Main page assets are **1020 x 700**. `key_nr.png` and `adv_nr.png` have a
  1 px `#585858` frame, a `#212020` background, and the Endgame Gear logo plus
  `XM2we` wordmark in the header (`y≈30..77`, logo left of the wordmark).
- `led_nr.png` and `macro_nr.png` are also 1020x700 but have a `#3c3b3c`
  background, no logo/wordmark in the header, and a lighter bottom border
  (`#717171` in `led_nr.png` / `#656565` in `macro_nr.png` samples). They are
  page skins, not necessarily standalone windows.
- `Cfg.ini` theme values: text `240,240,240`; button text normal `240,240,240`,
  hover `255,255,255`, down `255,197,11`; list background `33,33,33`, list
  accent `90,90,90`, list text normal `230,230,230`, down `0,0,0`; menu text
  normal `255,255,255`, hover/down `0,0,0`; CPI mark red `255,0,0`; edit colour
  `204,204,204`.
- Page navigation art: `navi1_nr/dn`..`navi4_nr/dn` are 60x49 each, grey
  normal and yellow (`#fdc415`-like) active; icons are gear, slider/controls,
  boxed plus, and lightbulb respectively. `en/text.xml` page labels, in order,
  are **Key Settings**, **CPI Settings**, **Macro**, **Lighting**.
- Header labels in text: `tc_version` = **Driver version:  1.0**,
  `tc_fwver2` = **Firmware version:  **, `tc_msg21` =
  **Endgame Gear, All Rights Reserved.**, `tc_msg24` =
  **HomePage  -  www.endgamegear.com** (plus `tc_web` raw URL and `tc_msg30`
  **Support**).

## 3. Screen-by-screen geometry and text evidence

### 3.1 Key Settings — page 1 (`key_nr.png`)

Observed geometry:

- Page art 1020x700, opaque RGB; panel `#3c3c3c` at **x=24..321, y=169..657**
  (**298 x 489**), with space left on the background until runtime
  controls are drawn.
- Mouse button diagram `skins/3501/mouse_nr.png` is **550 x 450**; non-zero
  alpha bbox **x=22..521, y=47..392**. It is a top-view XM2we with six
  19x19 numbered callout boxes:
  - left boxes: **1** at x=22..40,y=100..118; **4** at x=22..40,y=181..199;
    **5** at x=22..40,y=222..240; **6** at x=22..40,y=265..283.
  - right boxes: **2** at x=503..521,y=100..118; **3** at x=503..521,y=147..165.
  - connector lines end in open circles near the boxes (left circle centres
    ≈(60,y), right ≈(489,y)) and meet target dots at: left button ≈(223,108)
    for 1; right button ≈(320,108) for 2; wheel/scroll ≈(275,108), routed down
    and across at y=156, for 3; side buttons ≈(184,190) for 4 and ≈(184,231)
    for 5; dotted line at y=274 ending at ≈(317,274) inside the lower body for
    6. Callout 6’s dotted style and body endpoint distinguish it from a normal
    side button; its meaning is not labelled in the asset.
- Separate `skins/number/number1.png`..`number12.png` are 18x18 transparent
  white-number overlays; the 1..12 range is larger than the six diagram
  callouts.
- Key-list/control assets available in the same skin directory:
  `button_nr.png` 222x19, `button2_nr.png` 80x27, `reset_nr.png` 111x27,
  `combo_nr.png` 147x30, `combo2_nr.png` 83x19, `combo3_nr.png` 111x30,
  `check_nr/dn.png` 11x11, `radio_nr/dn.png` 12x12, `slider.png` 9x10,
  `slider1/2.png` 11x11, `key_time.png` 170x30, `bar_nr/ov.png` 261x5,
  `dpibar_nr/ov.png` 390x5, `longbar_nr/ov.png` 650x5, `min/exit/help_nr.png`
  25x25, `color.png` 173x173, `mac_d/m/t/u.png` 11x11.
  Their runtime coordinates are not present in these text/PNG files; placement
  is compiled into `OemDrv.exe`.

Observed text-backed controls (all are labels in `en/text.xml`; active/hidden
status where config implies it is marked in §5):

- Colours/targets: `tc_click` **Left button**, `tc_menu` **Right button**,
  `tc_middle` **Middle button**, `tc_forward` **Forward**, `tc_back` **Back**,
  `tc_scrollup` **Scroll Up**, `tc_scrolldown` **Scroll Down**, `tc_dbclick`
  **Double Click**, `tc_rdbclick` **R-Double Click**, `tc_key_off` **Disable**.
- CPI actions: `tc_dpi` **CPI**, `tc_dpiadd` **CPI +**, `tc_dpisub` **CPI -**,
  `tc_dpiloop` **CPI toggle**, `tc_adv_str28` **CPI Lock**, `tc_snipe`
  **DPI Lock**.
- Special/mode actions: `tc_three` **Three click**, `tc_fire` **Fire key**,
  `tc_singlekey` **Single key**, `tc_rgb` **RGB ON/OFF**, `tc_rgbsw`
  **RGB Switch**, `tc_reportsw` **Polling rate switch**, `tc_prosw`
  **Profile Switch**, `tc_mac_def` **Macro**, `tc_msg11` **Macro Key**,
  `tc_msg25` **Macro**.
- Media: `tc_PL` **Play/Pause**, `tc_stop` **Stop play**, `tc_pre_media`
  **Previous**, `tc_next_media` **Next**, `tc_vol_up` **Volume up**,
  `tc_vol_dw` **Volume down**, `tc_mute` **Mute**.
- Windows/system app keys: `tc_windows` **Windows**, `tc_kbmedia_stop`
  **Stop web**, `tc_kbmedia_search` **Search**, `tc_kbmedia_mail` **Email**,
  `tc_kbmedia_main` **Home page**, `tc_kbmedia_explore` **Explorer**,
  `tc_kbmedia_cal` **Calculator**, `tc_kbmedia_refresh` **Refresh**,
  `tc_kbmedia_favor` **Favorites**, `tc_kbmedia_msel` **Media Player**,
  `tc_ex1` **Win+D**, `tc_ex2` **Win+Tab** (English only; no `sc` equivalents).
- Combinations/keystroke: `tc_combokey` **Key combination**, `tc_media`
  **Multimedia**, `tc_msfun` **Mouse button**, `tc_shift` **Keystroke**,
  `tc_mode1/2/3` **Mode1/2/3**.
- Constraints/prompts: `tc_msg1` **At least one button must be configured as
  "click"!**; `tc_msg7` **Please input new key：**; `tc_combo_tips`
  **Please enter keystroke:**; `tc_msg29` **The number of key has reached its
  maximum.** (SC says a combination can contain at most three keys); `tc_tip1`
  **The name contains illegal characters.**
- Fire-key timing text: `tc_str1` **Times ( 0-3 )**, `tc_str2`
  **Speed ( 3-255 )**, `tc_str3` **When the time is 0, it continues to fire
  until the key are released.** (SC differs: `间隔 ( 10-255 )`, i.e. interval
  10–255, not 3–255; see §7.)

Observed device defaults in `[DEV_1]` (`KM=12`, ten `K*_1` tuples present):

| Key | Value `(type, code, modifier, index)` |
|---|---|
| `K1_1` | `0x01,0x11,0x00,0x01` |
| `K2_1` | `0x01,0x13,0x00,0x02` |
| `K3_1` | `0x01,0x12,0x00,0x03` |
| `K4_1` | `0x01,0x14,0x00,0x05` |
| `K5_1` | `0x01,0x15,0x00,0x04` |
| `K6_1` | `0x08,0xAA,0x00,0x06` |
| `K7_1` | `0x08,0xA2,0x00,0x07` |
| `K8_1` | `0x08,0xA2,0x09,0x08` |
| `K9_1` | `0x08,0xA2,0x00,0x09` |
| `K10_1` | `0x08,0xA2,0x00,0x0A` |

Only ten defaults are listed although `KM=12`; the four-field tuple format is
explicitly called out by `PROTOCOL.md`, but the exact physical-control mapping
of the codes and the missing two slots are not established here. Note the
non-monotonic index in `K4_1`/`K5_1` (`05`/`04`).

### 3.2 CPI Settings / advanced page — page 2 (`adv_nr.png`)

Observed geometry:

- Page art 1020x700; background `#212020`, header logo/wordmark as shared.
- Three `#3c3c3c` panels:
  - left: **x=24..563, y=169..553** (**540 x 385**);
  - right upper: **x=574..994, y=169..282** (**421 x 114**);
  - right lower: **x=574..994, y=292..403** (**421 x 112**);
  - gaps: 10 px horizontally (`564..573`), 9 px vertically (`283..291`).
- Remaining area below/right is empty background in the skin; runtime controls
  are not positioned in the asset.

Observed `[DEV_1]` profile values:

- `DPIH=64`, `DM=4`, `DPIRANGE=50,10000,50,10100,19000,100`;
- `DPI=400,800,1600,3200`;
- `DC=0,0,255, 0,255,0, 255,255,0, 255,0,0` (blue, green, yellow, red for four
  stages);
- `DEFLEVEL=1`, `ptMark=380,1`, `clrDpiMark=255,0,0`, `DR=0x1000`;
- `Debounce=3`, `ShowLOD=2`, `ShowMainEffect=0`, `ShowDpiLED=0`, `ShowSys=0`,
  `OldAdvDlg=1`, `ApplyNow=1`.

Observed text-backed controls/settings:

- CPI/stages: `tc_page2` **CPI Settings**, `tc_msg22` **CPI**, `tc_adv_str19`
  **CPI Stages**, `tc_msg19` **XY Independent**, `tc_adv_str25`
  **Horizontal**, `tc_adv_str26` **Vertical**, `tc_adv_str10` **Speed**,
  `tc_msg266` **Double-shock for precise DPI value setting** (SC: double-click
  to adjust CPI precisely), `tc_msg28` is present only in SC (“cannot disable
  all CPI stages”).
- Sensor/performance: `tc_adv_str6` **Polling Rate**, `tc_adv_str9` **LOD**,
  `tc_adv_str21` **Debounce**, `tc_adv_str12` **Ripple control**,
  `tc_adv_str13` **Angle snapping**, `tc_adv_str17` **Motion sync**,
  `tc_debounce_tips` warns that lowering debounce can cause double-click and
  suggests 8 ms or raising it until double-clicks stop.
- Power/light interaction: `tc_adv_str20` **Dormancy time**,
  `tc_adv_str23` **Turn off light when moving**, `tc_adv_str22` **Min**,
  `tc_adv_str24` **Second**, `tc_adv_str29` **Please turn on the light switch
  first**.
- Windows pointer group: `tc_adv_str1` **Double-click speed**, `tc_adv_str2`
  **Mouse sensitivity**, `tc_adv_str3` **Scrolling speed**, `tc_adv_str4`
  **Scroll one page**, `tc_adv_str5` **Improve pointer precision**,
  `tc_adv_str18` **Mouse Parameters** (SC calls this “Windows system
  settings”), `tc_adv_str27` **Move event**. `ShowSys=0` implies this group is
  hidden/disabled in this configuration.
- Lighting labels that share the advanced string table: `tc_adv_str7`
  **Brightness**, `tc_adv_str8` **LED Effect**, `tc_adv_str11`
  **Predefined Color**, `tc_adv_str14` **DPI Effect**.
- Range/constraints: `DPIRANGE` steps are 50 over 50–10,000, then 100 over
  10,100–19,000; `PROTOCOL.md` records that the GUI’s factory defaults are
  400/800/1600/3200 and that its displayed values may be defaults before a
  mouse connects.

### 3.3 Macro — page 3 (`macro_nr.png`)

Observed geometry:

- Page art 1020x700, background `#3c3b3c`, no header logo.
- Left panel **x=24..699, y=169..670** (**676 x 502**); right panel
  **x=716..994, y=169..670** (**279 x 502**); 16 px gutter (`700..715`).
- Inside left panel (from `macro_nr.png` pixels):
  - two rounded 224x27 header/input outlines at **x=103..326, y=215..241**
    and **x=404..627, y=215..241**;
  - two `#212121` list areas **x=103..327, y=246..623** (**225 x 378**) and
    **x=404..628, y=246..623** (**225 x 378**);
  - two pairs of `#686868` buttons at **y=631..653**: left pair
    x=103..212 and x=217..326 (each 110x23), right pair x=404..513 and
    x=519..627 (109x23 and 109x23).
- Inside right panel: a pill/rounded-left bar **x=759..916, y=215..244**
  (**158 x 30**) with a 12x12 red dot at **x=769..780, y=224..235**.
  Its runtime role is not encoded in the asset/text.
- `Cfg.ini` gives legacy list rectangles `rcMacroList=100,85,326,464`,
  `rcKeyList=401,85,627,464`, `MacroOptX=756`, `MacroDir=1`,
  `MacroHasMsKey=0x07`, `MinDelay=1`, `InsertBefore=1`. They align by
  left/right limits with the two list columns, but their top/bottom values do
  not match the 1020x700 art pixel-for-pixel, so they are likely old/client
  coordinates or geometry for a different layout.

Observed macro strings/flows:

- Page/controls: `tc_page3` **Macro**, `tc_macro_start` **Start record**,
  `tc_macro_stop` **Stop record**, `tc_macro_list` **Macro list**,
  `tc_macro_key_list` **Key list**, `tc_macro_auto` **Automatic recording time
  delay**, `tc_macro_loop` **Insert event**, `tc_macro_loop1` **Cycle times**,
  `tc_macro_loop2` **Cycle until the key released**, `tc_macro_loop3`
  **Cycle until any key pressed**.
- Actions: `tc_macro_msg3` **Import macro**, `tc_macro_msg4` **Export**,
  `tc_macro_msg5` **New macro**, `tc_macro_msg6` **New macro folder**,
  `tc_macro_msg7` **Modify**, `tc_macro_msg10` **Delete**,
  `tc_macro_msg19` **Save**, `tc_macro_msg20` **Rename**,
  `tc_macro_msg21` **Batch Import**, `tc_macro_msg22` **Batch Export**,
  `tc_msg32` **Export Profile**, `tc_msg33` **Import Profile**.
- Event labels: `tc_macro_msg14` **Key down**, `tc_macro_msg15` **Key up**,
  `tc_macro_msg16` **Delay**; SC also supplies `tc_msg16/17/18` as
  Key Down/Key Up/Delay, whereas English leaves those three empty.
- Prompts/errors: `tc_macro_msg1` **Please select a macro first.**,
  `tc_macro_msg2` **Please select a macro folder first.**, `tc_macro_msg8`
  **This directory has a file with the same name.**, `tc_macro_msg9`
  **Right-click on the items for editing.**, `tc_macro_msg11/12/13` prompts for
  macro name / delay ms / directory name, `tc_macro_msg17` **Please stop
  recording macro.**, `tc_macro_msg18` and `tc_msg29` note maximum key counts,
  `tc_msg9` asks whether to create a macro when none exist.
- Important status: `ShowMacro=0`; the Macro page and its assets/strings are
  shipped but inferred to be hidden/disabled in the XM2we configuration.

### 3.4 Lighting — page 4 (`led_nr.png`)

Observed geometry:

- Page art 1020x700, background `#3c3b3c`, no header logo.
- Left panel **x=24..451, y=169..670** (**428 x 502**) containing a dark
  rounded preview/control well **x=83..384, y=555..638** (**302 x 84**).
- Right panel **x=530..952, y=478..670** (**423 x 193**), 78 px gap from the
  left panel.
- `skins/3501/mouse_led.png` is **400 x 250** transparent art: visible artwork
  bbox x=0..393,y=39..204; opaque core x=28..389,y=43..203. The pictured mouse
  is shown in side profile with cable (versus the top view in `mouse_nr.png`);
  inferred as the Lighting preview asset, exact placement not stored here.

Observed lighting strings/config:

- `tc_page4` **Lighting**, `tc_msg23` **LED**, `tc_adv_str7` **Brightness**,
  `tc_adv_str8` **LED Effect**, `tc_adv_str11` **Predefined Color**,
  `tc_adv_str14` **DPI Effect**, `tc_adv_str20` **Dormancy time**,
  `tc_adv_str23` **Turn off light when moving**, `tc_adv_str29` **Please turn
  on the light switch first**.
- Seven effect labels: `tc_led_mode1` **Steady**, `tc_led_mode2`
  **Breathing**, `tc_led_mode3` **Streaming**, `tc_led_mode4` **Neon**,
  `tc_led_mode5` **Single color flow**, `tc_led_mode6` **Colorful breathing**,
  `tc_led_mode7` **OFF**. This count matches the seven `LedOpt1..LedOpt7`
  rows in `Cfg.ini`.
- Raw `Cfg.ini` lighting values (field meanings are not documented in the
  files): `LEDParam=3,10,8,255,0,255`; `LedOpt1=0,6,0,0,1,255,0,0`;
  `LedOpt2=6,6,0,0,1,255,0,255`; `LedOpt3=8,10,0,0,0`;
  `LedOpt4=6,6,0,0,0`; `LedOpt5=6,6,0,0,1,255,0,0`;
  `LedOpt6=6,6,0,0,0`; `LedOpt7=0,0,0,0,0`.
- `ShowMainEffect=0` and `ShowDpiLED=0` imply the main lighting-effect selector
  and CPI/Dpi LED controls are hidden or disabled for this profile; the basic
  colour wheel (`color.png`) and effect labels remain in the shared assets.

### 3.5 Dialogs, overlays, tray and status assets

Observed fixed-size assets (all PNG, RGBA unless noted):

| Asset | Size / geometry | Visual/observable role |
|---|---|---|
| `msg.png` | 448 x 237, full opaque | dark vertical-gradient rounded message/dialog panel |
| `msg_nr.png` | 448 x 154, full opaque | shorter rounded message/dialog panel; exact distinction from `msg.png` unknown |
| `msg2_nr.png` | 400 x 340, full opaque | dark panel with 40 px top header strip (top strip colour `#656565` → header/body transition) |
| `progress_nr.png`, `progress_ov.png` | 530 x 161, opaque RGB | progress/status panels with a thin 5 px bar around mid-height; normal/hover variants; likely update/wait progress, exact trigger unknown |
| `notify.png` | 180 x 180 | square notification/background asset; runtime role inferred |
| `power1..4.png`, `power_charging.png`, `power_empty.png`, `power_full.png` | 37 x 22 each | battery/tray icons: 1..4 level styles, charging bolt, empty, full |
| `check_nr/dn.png` | 11 x 11 | checkbox |
| `radio_nr/dn.png` | 12 x 12 | radio button |
| `menu_nr/ov.png`, `menusub_nr/ov.png` | 200 x 20 each | menu / submenu strip normal/hover |
| `mac_d/m/t/u.png` | 11 x 11 each | macro event markers (down/up/timing etc.; exact letter mapping inferred from names) |
| `slider.png`, `slider1/2.png` | 9x10, 11x11 | slider track/thumb indicators |
| `button2_nr.png`, `reset_nr.png`, `key_time.png` | 80x27, 111x27, 170x30 | generic buttons / reset / timing input |

String-backed dialog/flow catalogue (not runtime-executed):

1. **Startup / device connection.**
   - Version labels: `tc_version` **Driver version:  1.0**, `tc_fwver2`
     **Firmware version:  **; window/menu labels `tc_config`
     **Configuration**, `tc_exit` **Exit**.
   - Error/status labels: `tc_msg15` **Gaming mouse is disconnected**,
     `tc_msg10` **The mouse is now offline, please move or power on the
     mouse.**, `tc_msg36` **There's more than one device exist, Please keep
     only one device is connected to the PC.**, `tc_adv_str16` **Device
     unmatched**, `tc_adv_str15` **Please try again after 10 seconds**.
   - Busy/result: `tc_msg12` **Please wait...** (SC adds “program is updating
     settings”); `tc_msg13` is **empty in English**, while SC has “setting
     update error...”. `tc_msg27` **Sleep**, `tc_msg31` **Switch mode**,
     `tc_msg37/38` **Slow/Fast** are also present.
   - `Cfg.ini` `GoWithNoDev=0`, `MatchStr=0`, `Pop=1`, `AutoSw=0`,
     `TrayIcon=3`, `Debug=0`, `UIDebug=0` govern runtime/device behaviour;
     their exact code paths are not established by static files.

2. **Profile actions.**
   - `tc_msg35` **Profile**, `tc_msg14` **Current Profile**,
     `tc_msg2` **Please input profile name：**, `tc_msg3`/`tc_msg34`
     **Rename Profile**, `tc_msg32` **Export Profile**, `tc_msg33`
     **Import Profile**.
   - Confirmations: `tc_msg5` **Are you sure you want to restore？**,
     `tc_msg6` **Are you sure you want to delete？**.
   - File-name errors: `tc_tip1` **The name contains illegal characters.**
     (both languages); `tc_tip2` “open file failed, error code” and `tc_tip3`
     “not a valid configuration file” exist **only in `sc/text.xml`**, not in
     English.

3. **Key assignment.**
   - Select a mouse key (six callout positions in `mouse_nr.png`; twelve
     numbered overlays exist) or a list entry, choose a function from the
     categories above; **Disable** uses `tc_key_off` (SC: “待定义按键”).
   - Choosing Macro when none exists triggers `tc_msg9` **There are currently
     no available macros, whether now create？**; macro assignment labels
     `tc_msg11` **Macro Key**, `tc_msg25` **Macro**.
   - Validation: `tc_msg1` requires at least one **Left button** assignment;
     `tc_msg7` asks for a new key; `tc_combo_tips` asks for a keystroke;
     `tc_msg29` enforces the key/combination limit. Fire-key settings
     `tc_str1..3` are present in text but `ShowFireKey=0` implies hidden.

4. **Macro editor** (`ShowMacro=0` inferred hidden).
   - Start/stop recording, distinguish Key down / Key up / Delay events, edit
     via right-click context actions (Modify/Delete/Rename/Save), create macro
     or folder, import/export singly or in batch; prompts/errors listed in
     §3.3. Delete confirmation can reuse `tc_msg6`.

5. **Firmware update / long operation.**
   - `tc_msg8` **Firmware Update**, `tc_msg12` **Please wait...**, and
     `progress_nr/ov.png` support a firmware/progress flow, but no firmware
     file or updater control strings beyond these are present in the inspected
     config/text, so the exact entry point and states are unknown.

6. **Tray / notifications.**
   - `TrayIcon=3`, `appico.ico` (96x96), `notify.png` (180x180), and the seven
     37x22 power icons indicate tray/status presentation including battery,
     charging, empty/full; exact icon-state mapping to `power1..4` is not
     proven. `Pop=1` likely enables popup/notification behaviour (inferred).

## 4. Feature flags: active vs disabled (inferred from `[OPT]`/`[DEV_1]`)

| Key / value | Direct evidence | Inferred UI effect | Confidence |
|---|---|---|---|
| `ShowMacro=0` | `[OPT]` | Macro page/controls hidden or disabled despite full `macro_nr.png` and macro strings | High for hiding, runtime path unverified |
| `ShowFireKey=0` | `[OPT]` | Fire-key option and `tc_str1..3` controls hidden | Medium-high |
| `ShowSys=0` | `[OPT]` | Windows pointer-settings group (`tc_adv_str1..5`, etc.) hidden | Medium-high |
| `ShowMainEffect=0` | `[DEV_1]` | Main lighting effect selector hidden | Medium |
| `ShowDpiLED=0` | `[DEV_1]` | DPI/CPI LED effect control hidden | Medium |
| `ShowLOD=2` | `[DEV_1]` | LOD control shown, possibly with mode/value 2; exact meaning not documented | Medium for presence, low for `2` |
| `OldAdvDlg=1` | `[OPT]` | Legacy advanced-dialog layout (`adv_nr.png`) selected | Medium |
| `ApplyNow=1` | `[OPT]` | Edits applied without a separate Apply step, or Apply button suppressed; `tc_apply` still exists | Low-medium |
| `BtnTips=0` | `[OPT]` | Tooltips disabled | Medium |
| `AutoSw=0` | `[OPT]` | Automatic switching disabled/off; exact feature unknown | Low |
| `GoWithNoDev=0` | `[OPT]` | No-device path disabled or restricted; see conflict in §7 | Low |
| `MatchStr=0` | `[OPT]` | Device matching mode off; IDs still given by `VID/PID/PID2` | Low |
| `Pop=1` | `[OPT]` | Popup/notification enabled | Low-medium |
| `TrayIcon=3` | `[OPT]` | Mode 3 uses the loaded application icon for the tray | High |
| `Debug=0`, `UIDebug=0` | `[OPT]` | Debug/UI-debug disabled | High |
| `ApplyNow=1` + `tc_ok/tc_cancel/tc_apply` | text | Dialog buttons **OK**, **Cancel**, **Apply** exist; per-screen visibility unknown | — |

Other shipped but not directly geometry-linked assets include the 173x173
colour wheel, 530x161 progress panels, and `mak.skn` (unreadable, 520 bytes).

## 5. Protocol/model facts from `PROTOCOL.md` relevant to the UI

These are documented findings from the vendor binary/hardware in `PROTOCOL.md`,
not new observations from the skins:

- IDs: `VID=0x3367`, wired `PID=0x1960`, receiver `PID2=0x1961`; sensor
  `0x3370`, `CID=0x35`, `MID=0x01`.
- Command framing on feature report `0x08` (17 bytes), replies as input report
  `0x09`, checksum `(0x55 - sum(bytes[0..15])) & 0xFF`; max 10 data bytes.
- Opcodes: `0x03` link, `0x04` battery `[percent, charging]`, `0x07` EEPROM
  write, `0x08` EEPROM read; `0x02`, `0x0F`, `0x10` known by name/read only.
- EEPROM `0x00..0xB4`: header/polling at `0x00`, CPI slots at `0x0C`,
  indicator colours at `0x2C`, LED effect at `0x4C`, KeyMatrix at `0x60`
  (16 records), LOD at `0x0A` and settings at `0xA0..0xB4` (`0xA9` debounce).
- Polling mask/rate: `0x08`=125 Hz, `0x04`=250 Hz, `0x02`=500 Hz,
  `0x01`=1000 Hz; the mouse’s physical button cycles polling rate, **not CPI
  stage**.
- CPI: `CPI=(x+1)*50` or `*100` per multiplier; slot 1 (`0x0C`) is the captured active
  CPI and writing it takes effect immediately.
- Sleep: EEPROM commands go unanswered after ~4 s idle unless the mouse is
  moved; `0x03` and `0x04` remain cached. See [profile research](protocol-research.md)
  for the corrected stage header and PAW3370 axis decoding.
- UI consequence: defaults in `Cfg.ini`/GUI are configuration defaults and can
  mask the true device EEPROM state before connection.

## 6. Geometry quick reference

| Page/asset | Canvas | Main regions (inclusive pixel bounds) |
|---|---|---|
| `key_nr.png` | 1020x700 | panel x24..321,y169..657 (298x489); header logo/wordmark y≈30..77 |
| `adv_nr.png` | 1020x700 | left x24..563,y169..553 (540x385); right-top x574..994,y169..282 (421x114); right-bottom x574..994,y292..403 (421x112) |
| `macro_nr.png` | 1020x700 | left x24..699,y169..670 (676x502); right x716..994,y169..670 (279x502); lists x103..327 and x404..628, y246..623 (225x378); header outlines x103..326 and x404..627, y215..241; bottom buttons x103..212, x217..326, x404..513, x519..627, y631..653; right pill x759..916,y215..244 with red dot x769..780,y224..235 |
| `led_nr.png` | 1020x700 | left x24..451,y169..670 (428x502), inner well x83..384,y555..638 (302x84); right x530..952,y478..670 (423x193) |
| `3501/mouse_nr.png` | 550x450 | callouts described in §3.1; boxes 19x19 at x22/503; opaque bbox x22..521,y47..392 |
| `3501/mouse_led.png` | 400x250 | artwork bbox x0..393,y39..204; opaque core x28..389,y43..203 |
| `msg.png` / `msg_nr.png` / `msg2_nr.png` | 448x237 / 448x154 / 400x340 | full-canvas panels; `msg2_nr` has 40 px top strip |
| `progress_nr/ov.png` | 530x161 | full-canvas progress panel |

## 7. Uncertainties and conflicts

1. **No runtime layout.** Exact positions/sizes of individual controls
   (buttons, sliders, combo boxes, tabs, labels) are compiled into
   `OemDrv.exe`; they are not in `Cfg.ini`, `text.xml`, or PNG metadata.
   `mak.skn` is an opaque 520-byte binary with no readable structure, so its
   role/content is unknown without binary reverse engineering (out of scope).
2. **Screen-to-asset mapping is inferred by naming/content.** `key_nr.png` →
   page 1, `adv_nr.png` → CPI/advanced page 2, `macro_nr.png` → page 3,
   `led_nr.png` → page 4 is consistent with page labels and icon/art names,
   but was not observed by launching the program. Why `key_nr`/`adv_nr` contain
   the header logo while `led_nr`/`macro_nr` do not is also unexplained.
3. **Disabled-feature evidence vs shipped assets.** `ShowMacro=0` strongly
   implies Macro UI is disabled, yet `macro_nr.png`, macro icons, and all macro
   strings are shipped. Similarly Fire key, Windows settings, main LED effect,
   and DPI LED text/controls exist while their respective flags are `0`.
   Whether the code hides, greys out, or ignores them is unknown.
4. **`KM=12` vs ten defaults.** `PROTOCOL.md` says 12 KeyMatrix slots, and
   `Cfg.ini` sets `KM=12`, but only `K1_1`..`K10_1` defaults are present; the
   last two slots’ defaults and full `(type,code,modifier,index)` semantics are
   unknown. The tuple values also differ in form from the decoded type-`0x01`
   bitmask documented in `PROTOCOL.md`, so no 1:1 decoding should be assumed.
5. **Mouse diagram callout 6.** Its dotted line ends at ≈(317,274) inside the
   lower mouse body, unlike the five solid lines to buttons/wheel/side buttons.
   The asset has no text label for it; likely a sixth control/indicator, but
   identity is unknown. `number1..12` overlays do not resolve it.
6. **Macro right-panel pill/red dot and macro list config mismatch.** The
   158x30 pill with red dot in `macro_nr.png` has no label. `rcMacroList`/
   `rcKeyList` values do not match the current 1020x700 pixel list rectangles
   (x offsets close, y offsets differ substantially), suggesting legacy or
   client-relative coordinates; not verified.
7. **`GoWithNoDev=0` vs `PROTOCOL.md`.** `PROTOCOL.md` says the vendor GUI
   shows factory defaults when not connected to a mouse, while
   `GoWithNoDev=0` appears to disallow a no-device path. These may refer to
   different stages (initial UI vs configuration/apply), or one may be
   misleading; static files do not settle it.
8. **Language asymmetries and string bugs.** Both files have 178 keys, but:
   - EN has `tc_ex1`, `tc_ex2`; SC lacks them.
   - SC has `tc_tip2`, `tc_tip3`; EN lacks them.
   - EN leaves `tc_msg13`, `tc_msg16`, `tc_msg17`, `tc_msg18`, `tc_msg20`,
     `tc_msg28`, `tc_profile`, `tc_mutex`, `tc_mainweb`, `tc_customkey` empty;
     SC fills `tc_msg13`, `tc_msg16`, `tc_msg17`, `tc_msg18`, `tc_msg28` (plus
     `tc_msg20` is empty in both).
   - `tc_str2`: EN **Speed ( 3-255 )** vs SC **间隔 ( 10-255 )** (interval
     10–255); range mismatch.
   - `tc_key_off`: EN **Disable** vs SC **待定义按键** (“key to be defined”);
     `tc_adv_str18`: EN **Mouse Parameters** vs SC “Windows system settings”;
     `tc_msg29`: EN generic max-key warning vs SC explicitly “at most three
     keys in a combination”.
   - `tc_msg266` is an unusual key name in both files (likely intended
     `tc_msg26`) and EN says **“Double-shock”** for precise CPI adjustment.
   - Several Chinese strings use full-width punctuation (`：`, `？`) while
     English mixes ASCII/full-width (`tc_str2`, `tc_msg2/5/9`); cosmetic but
     visible if rendered verbatim.
9. **Battery/telemetry caveats.** Per `PROTOCOL.md`, battery percentage is a
   voltage estimate without a fuel-gauge IC, and the app’s `0x03` link can drop
   briefly while charging; the tray power icons reflect coarse states, not a
   calibrated gauge.
10. **Asset-only states are approximate.** Exact sizing/placement of dialogs,
    hover variants, tray notification behaviour, firmware-update use of
    `progress_*`, and the meaning of `power1..4` vs charging/full/empty are
    inferred from names/art, not runtime observations.

### XM2we axis visibility

The English resources include XY Independent, but the v1.0 XM2we Cfg.ini
omits ShowXY. The loader at 0x44AAAB passes zero as its default and stores
the result at offset 0x634. The visibility branch at 0x4398A1 maps zero to
hide and nonzero to show. This is static evidence, without a running Windows
session. The Blood editor uses one linked slider per stage. Reading a mixed
profile preserves the original axes until that stage is edited.

### Tray artwork

The v1.0 executable loads appico.ico at 0x43B2B7–0x43B2FB and stores it at
offset 0x9714. It falls back to embedded resource 128 if loading fails.
TrayIcon mode 3 takes the branch at 0x43B5A7 to the tray initializer, which
copies that same handle at 0x43E01C–0x43E02D. Both ports use the original icon
from the installer. AppKit tints its alpha mask in the macOS menu bar. Battery information appears inside the menu.
