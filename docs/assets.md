# XM2we Windows v1.0 extracted application assets

## Scope and provenance

- **Source:** the local `ext/app/` tree extracted from the XM2we Windows v1.0 installer. The installer was extracted using innoextract.
- **Catalog method:** read-only shell inspection on 2026-12-23 using `find`, `file`, `sha256sum`, Pillow for PNG dimensions, and direct parsing of the ICO directory and DIB header.
- **Inventory basis:** all 79 regular files extracted under `ext/app/`. Paths below are relative to `ext/app/`. No binaries are embedded or copied into this document.
- **Role basis:** filenames, visual inspection of the images, `Cfg.ini` language entries, and asset paths found in `OemDrv.exe`. Roles are descriptive; runtime behavior was not disassembled or executed. `OemDrv.exe` also references some names not present in this extracted tree (for example `open.png`, `close.png`, `mouse_dn.png`, and `skins/macro/`), which are not part of this inventory.

## Summary

- **Files:** 79 total, 3,184,111 bytes.
- **Images:** 72 total — 71 PNG files (800,673 bytes) and 1 ICO file (38,078 bytes).
- **Non-image files:** 7 total, 2,345,360 bytes (executables/DLLs, configuration, two language XML files, and `skins/mak.skn`).
- **Duplicates:** one byte-identical pair: `skins/power4.png` and `skins/power_full.png` share SHA-256 `619256c1edd742cb8b4a59a20e476ffe3baa39c741a1a4a636535f231efeb6ba`.
- **ICO sizes:** `appico.ico` contains exactly one icon image: **96 × 96, 32 bpp, uncompressed DIB**. Directory/payload layout: 6-byte ICO header + one 16-byte directory entry = 22-byte header area; payload is 38,056 bytes (40-byte `BITMAPINFOHEADER` + pixel/XOR and AND masks), total file 38,078 bytes. There are no 16, 24, 32, or 48 px entries.

### Image groups

| Group | Count | Bytes | Notes |
|---|---:|---:|---|
| Main page backplates | 4 | 491,701 | 1020 × 700 page backgrounds |
| Device artwork (`skins/3501/`) | 2 | 110,670 | Mouse diagram and lighting view |
| Navigation tabs | 8 | 12,842 | Four tabs, each `_nr` and `_dn` |
| Bars and progress panels | 8 | 19,103 | Four `_nr`/`_ov` pairs |
| Buttons and window icons | 7 | 22,611 | Individual controls/window buttons |
| Checkboxes, radios, and sliders | 7 | 17,676 | Check/radio normal+down pairs plus three slider sprites |
| Combo boxes and menu items | 7 | 10,167 | Three combo sizes; two menu/submenu pairs |
| Message/dialog panels | 3 | 29,697 | Three panel layouts |
| Color picker and notification | 2 | 23,709 | Color wheel and rounded black overlay |
| Macro marker glyphs | 4 | 8,980 | `mac_d`, `mac_m`, `mac_t`, `mac_u` |
| Power/battery indicators | 7 | 4,491 | Four levels, charging, empty, full |
| Number icons | 12 | 49,026 | Numbered 1–12, all 18 × 18 |
| **PNG total** | **71** | **800,673** | |
| Application icon (ICO) | 1 | 38,078 | 96 × 96, 32 bpp, one entry |

## Non-image files

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `Cfg.ini` | 3,132 | `f0b6e144979f47de6fe8faaa19ac0d52e2aea3ff9b5023e7220cb358b6bcc722` | UTF-16LE Windows INI configuration. Defines English (`en`) and Simplified Chinese (`sc`) language choices, device identifiers (VID/PID), DPI and LED defaults, macro settings, and layout coordinates. |
| `InitSetup.dll` | 56,320 | `72f5cfe575253eaff31e27ce8f70b4caaa079d2c42a4130515eecf7f0967115d` | PE32 x86 Windows DLL; setup-stage helper referenced by its filename. No internal code analysis performed. |
| `OemDrv.exe` | 2,211,328 | `dde6ea8721574414be693a1b3610b4fc3036ccb85342998860e7f0afd1af201b` | Main PE32 x86 GUI executable for the XM2we Windows configuration utility. Contains embedded icon/cursor resources and the skin-file path strings used to infer roles below. |
| `uninstall.dll` | 45,056 | `dd6f3aa4ea60679e527c3ee0bbd0acaf2044399dd2c8f079bfcdd6c53998d52e` | PE32 x86 Windows DLL; uninstall-stage helper referenced by its filename. No internal code analysis performed. |
| `en/text.xml` | 16,100 | `cd030ed381def1b60c9d5b4ebc924d2152a524c50f020ac8f9736bfbafe43135` | UTF-16LE XML UI string table, English. |
| `sc/text.xml` | 12,904 | `e8f53fe842e24296c8754df40d38ad4942c888dab539c2777d1fc4ce5be0700c` | UTF-16LE XML UI string table, Simplified Chinese. |
| `skins/mak.skn` | 520 | `37b5cbb7f53ee7fae123835fbe5a5f6735808d58d6b0fd94ea46d8cb35a52d29` | Opaque binary skin data referenced by `OemDrv.exe` as `skins/mak.skn`; format not decoded here. |

## Application icon (ICO)

| File | Entry count | Dimensions | Color depth | Bytes | SHA-256 | Role / variants |
|---|---:|---|---|---:|---|---|---|
| `appico.ico` | 1 | 96 × 96 | 32 bpp DIB | 38,078 | `60e0a80fc3b04a6c5f833631b353043a99198c99dc9220ab1caa7d26f8f547fa` | Application/installer icon. Only one size is stored; no alternate icon sizes or state variants. |

## PNG inventory

`nr` = normal/base appearance, `ov` = over/hover appearance, `dn` = down/pressed appearance. A dash means no counterpart is present in the extracted tree.

### Main page backplates

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/adv_nr.png` | 1020 × 700 | 39,812 | `e07697be61caf7c363349572ed33e92a483440844315eea0e42ec482e7a5d1c2` | Branded Advanced/settings page background with left panel and two right-side panel areas. | Normal/base only; no `adv_ov` or `adv_dn`. |
| `skins/key_nr.png` | 1020 × 700 | 34,518 | `3ab60ecfb4998440e8e49ae2459b975c941924a47fd3303293725e0698d7f1e8` | Branded Key Settings page background with left key-list panel. Opaque RGB. | Normal/base only. |
| `skins/led_nr.png` | 1020 × 700 | 287,971 | `4073d6927abab1b3803f14f54a3feaaca706d553bc2e6b59a97401b5e92911f8` | Lighting/LED page background with left preview area and lower-right panel. | Normal/base only. |
| `skins/macro_nr.png` | 1020 × 700 | 129,400 | `91acf4cd432eaa5144d7705c1b966efb22c70b2e86561bbe3c0d0bcab9dd4ede` | Macro page background with two list panes and right-side detail pane. | Normal/base only. |

### Device artwork (`skins/3501/`)

`OemDrv.exe` loads device artwork through a `skins/%02x%02x/` path; the extracted `3501/` directory contains the two mouse images below.

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/3501/mouse_nr.png` | 550 × 450 | 63,171 | `bff734b3c5bfdc5a7cc1796b316c59ea7315b2a0f44650cb9b2035e5e972bd49` | Top-down XM2we mouse diagram with button and wheel callout lines for button-assignment UI. | Normal diagram; no state pair in tree. Companion view: `skins/3501/mouse_led.png`. |
| `skins/3501/mouse_led.png` | 400 × 250 | 47,499 | `4994f58a4e9fe3f10228ccdec7de3fe8564f383cfd6f4cf14500b4a7f821e1df` | Angled side view of the mouse and cable for the lighting/LED preview area. | Separate lighting artwork; no state pair in tree. Companion view: `skins/3501/mouse_nr.png`. |

### Navigation tabs

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/navi1_nr.png` | 60 × 49 | 1,226 | `967bd601b08052ac246c54de1283c64ce373e4f01fb3c221f240f9f2f541c8e7` | Navigation tab 1 glyph: gear/settings. | Normal; down/pressed counterpart `skins/navi1_dn.png`. |
| `skins/navi1_dn.png` | 60 × 49 | 1,298 | `8d923568d3268df45a47a781c786c4612bdc53fa9f26075294d208cdd4c8a154` | Navigation tab 1 glyph: gear/settings. | Down/pressed; normal counterpart `skins/navi1_nr.png`. |
| `skins/navi2_nr.png` | 60 × 49 | 596 | `9f183c891d1d2d21642b5b694022504883d861824860c258d117397430ff41bc` | Navigation tab 2 glyph: three horizontal sliders/adjustments. | Normal; down/pressed counterpart `skins/navi2_dn.png`. |
| `skins/navi2_dn.png` | 60 × 49 | 576 | `4abc226385e2111182fd0ef21fcbefd422f3a1b6b52758e99823082bd1cd65f9` | Navigation tab 2 glyph: three horizontal sliders/adjustments. | Down/pressed; normal counterpart `skins/navi2_nr.png`. |
| `skins/navi3_nr.png` | 60 × 49 | 3,427 | `ce5738d5768896cfa375f9d290313b85c0ad2d0521373b2cd579647b96ad79fb` | Navigation tab 3 glyph: square with a plus sign. | Normal; down/pressed counterpart `skins/navi3_dn.png`. |
| `skins/navi3_dn.png` | 60 × 49 | 719 | `d58a8e46113ecc942628e9e4b3e2f0a5d9ec19505e70236e9404ca117e72640d` | Navigation tab 3 glyph: square with a plus sign. | Down/pressed; normal counterpart `skins/navi3_nr.png`. |
| `skins/navi4_nr.png` | 60 × 49 | 3,895 | `165528eb08f2043e2ada0ae8da9f30fa4b1e0ba2dce7e20125ec741ff49a76b8` | Navigation tab 4 glyph: light bulb. | Normal; down/pressed counterpart `skins/navi4_dn.png`. |
| `skins/navi4_dn.png` | 60 × 49 | 1,105 | `2e9a340930768ed306500584ed1217ecf429df52f43595eed02e2f0161a63b8f` | Navigation tab 4 glyph: light bulb. | Down/pressed; normal counterpart `skins/navi4_nr.png`. |

### Bars and progress panels

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/bar_nr.png` | 261 × 5 | 2,924 | `454c8acdcae8b6ea52c9f5a824dc799ca7f579a989f3281f4922d735daaeba11` | Short horizontal bar strip (control/status bar). | Normal; hover/over counterpart `skins/bar_ov.png`. |
| `skins/bar_ov.png` | 261 × 5 | 2,904 | `b884f520f9c7860a4c7b9c0e856aa10e4146cf9bc12bb7a47f9a40bf22e3f20c` | Short horizontal bar strip (control/status bar). | Hover/over; normal counterpart `skins/bar_nr.png`. |
| `skins/dpibar_nr.png` | 390 × 5 | 2,911 | `e544e1b327cd4ce50d3ccab5c24eea5fe129259a09e3616a8ffe38b9d1d0e031` | Horizontal DPI bar strip. | Normal; hover/over counterpart `skins/dpibar_ov.png`. |
| `skins/dpibar_ov.png` | 390 × 5 | 2,872 | `dd65f424c33dd647b217ededdd911862c65779e89a0cb59f3830e1c7e33e18ee` | Horizontal DPI bar strip. | Hover/over; normal counterpart `skins/dpibar_nr.png`. |
| `skins/longbar_nr.png` | 650 × 5 | 2,950 | `253811f38f2fe8f858362467a49fc25e24b9ff56a107e133e1b34f321a4271da` | Long horizontal bar strip. | Normal; hover/over counterpart `skins/longbar_ov.png`. |
| `skins/longbar_ov.png` | 650 × 5 | 2,928 | `440bbfadf24d5ff707c39ed34b459a50c00c703ffef65c722892a7a4cb35219f` | Long horizontal bar strip. | Hover/over; normal counterpart `skins/longbar_nr.png`. |
| `skins/progress_nr.png` | 530 × 161 | 837 | `6de0e8d7e9521a7e84fb910311fd4510c443d8933620e5e760909d365eea051a` | Progress/status panel with centered horizontal track; grey track in normal state. Opaque RGB. | Normal; active/highlight counterpart `skins/progress_ov.png` (yellow track). |
| `skins/progress_ov.png` | 530 × 161 | 777 | `adf765724fd3c42c2aca383a1e2824619780a9db589eaa988c1a7ffde2285b72` | Progress/status panel with centered horizontal track; yellow highlighted track. Opaque RGB. | Active/overlay; normal counterpart `skins/progress_nr.png`. |

### Buttons and window icons

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/button_nr.png` | 222 × 19 | 2,957 | `6ef245438b1dd8fba83a0b469c197fea8d2db09f4f22854f8882f42453b5cb35` | Wide dark button/strip with a down-chevron at the right edge. | Normal only; no sibling state file. |
| `skins/button2_nr.png` | 80 × 27 | 3,081 | `734ad1cc57c7594a24581878e849a7826ae2a5f5e784652566d9e4739c5b24de` | Compact rounded dark button face. | Normal only; no sibling state file. |
| `skins/reset_nr.png` | 111 × 27 | 3,090 | `afecf78aa9a5b255a0542a7f6b7fa085f32e778f9e3d5e9d26bbf4e74ca8a178` | Rounded dark Reset/action button face. | Normal only; no sibling state file. |
| `skins/key_time.png` | 170 × 30 | 3,070 | `eb15cf3bbf72eef52c0b011aaca84a73ea845b143aebff3f7331ed38df959bfe` | Time/value stepper strip with minus sign, value field, and plus sign. | Single composite sprite; no state pair. |
| `skins/exit_nr.png` | 25 × 25 | 3,604 | `9de46c802c8d4d4ca6136ebd4744de5b50c7895a811c3f0550d2d76ef746d0b2` | Close/exit window button icon. | Normal only. |
| `skins/help_nr.png` | 25 × 25 | 3,770 | `5b47a7f4e31acd4cf3c6e281a852720544ce5253d7c897e416a871407f159bad` | Help window button icon. | Normal only. |
| `skins/min_nr.png` | 25 × 25 | 3,039 | `ec17a8056236f427fcc98493c82988ff88bfbb86d6e4f508cb100687c7342bf8` | Minimize window button icon. | Normal only. |

### Checkboxes, radios, and sliders

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/check_nr.png` | 11 × 11 | 2,821 | `cefd49030686a8e9364a266901f8285a6954f135f49c144369fff762b026f844` | Unchecked checkbox. | Normal/unchecked; checked/pressed counterpart `skins/check_dn.png`. |
| `skins/check_dn.png` | 11 × 11 | 2,931 | `8b020b0156c8515ad3faeb79481cab9ef0b1c239bf681ae81d5eeea09a4d786a` | Checked checkbox with check mark. | Down/checked; unchecked counterpart `skins/check_nr.png`. |
| `skins/radio_nr.png` | 12 × 12 | 2,947 | `18d9a39368561b984a27eadee7795b97ec77786e392975bae6daf80201c52198` | Unselected radio button (ring). | Normal/unselected; selected counterpart `skins/radio_dn.png`. |
| `skins/radio_dn.png` | 12 × 12 | 331 | `81241cd6784568b69bcc4b4bb7123c09bde2ee28b2101a93be4db499fddfeda8` | Selected radio button (filled center). | Down/selected; unselected counterpart `skins/radio_nr.png`. |
| `skins/slider.png` | 9 × 10 | 2,889 | `8dfe8261a9dba729a3627c2e2b57954902d4e376f2e5272be66c8331db8dae2e` | Slider thumb/handle. | Thumb; sibling end/directional sprites are `slider1.png` and `slider2.png`. |
| `skins/slider1.png` | 11 × 11 | 2,883 | `e1a54071ba7e1d0623b5d3adabcfddbb293474110b11ba509788071e7310ae83` | Tapered slider end/directional wedge, orientation 1. | Companion sprite `slider2.png`; no `_nr`/`_ov`/`_dn` names. |
| `skins/slider2.png` | 11 × 11 | 2,874 | `9fe219fa55f8fd4085e74eb5c593f8533b21acd29ad023ceb4e254612d9a540d` | Tapered slider end/directional wedge, opposite orientation. | Companion sprite `slider1.png`; no `_nr`/`_ov`/`_dn` names. |

### Combo boxes and menu items

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/combo_nr.png` | 147 × 30 | 2,969 | `a6ef5e3b818ac3d5fea177c3d6ac7b6794decc6c85a81ac07b75a5d898342975` | Standard-width combo/drop-down field background. | Normal; size variants `combo2_nr.png`, `combo3_nr.png`; no state pair. |
| `skins/combo2_nr.png` | 83 × 19 | 2,957 | `5420eab558e0ae0eff88c8094b711339c2e37d55f44c031b958b219e02bbfc45` | Compact combo/drop-down field background. | Normal; size variants `combo_nr.png`, `combo3_nr.png`; no state pair. |
| `skins/combo3_nr.png` | 111 × 30 | 2,957 | `193cc7a8cfe4b4dd0255c4e29f1488eadfb4c6c5a133f79325fb63b74875ca46` | Medium combo/drop-down field background. | Normal; size variants `combo_nr.png`, `combo2_nr.png`; no state pair. |
| `skins/menu_nr.png` | 200 × 20 | 175 | `b1e1fde55eaeed87d83d42abefc23a806625adb26f798013709a0649856d598d` | Menu item background, normal state. Opaque RGB. | Normal; hover/over counterpart `skins/menu_ov.png`. |
| `skins/menu_ov.png` | 200 × 20 | 162 | `d06d53202652e822f5039574f61b1ed200c03b64a269a8139316dc27bec936cb` | Menu item background, hover/over state. Opaque RGB. | Hover/over; normal counterpart `skins/menu_nr.png`. |
| `skins/menusub_nr.png` | 200 × 20 | 454 | `89a7730aba73c8f246df2d415b73c08bb9ede20ea5094dfeab12441cd0a35695` | Submenu item background, normal state. Opaque RGB. | Normal; hover/over counterpart `skins/menusub_ov.png`. |
| `skins/menusub_ov.png` | 200 × 20 | 493 | `2710d848319197054242ec28265ba01f33bd7121ad05dbeca4df11e91ae704b2` | Submenu item background, hover/over state. Opaque RGB. | Hover/over; normal counterpart `skins/menusub_nr.png`. |

### Message/dialog panels

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/msg.png` | 448 × 237 | 3,831 | `c84471d6294457527a389dc3e59c302155a1de657f08be56290cb34767c85f32` | Tall rounded gradient message/dialog panel background. | Single layout; no named state pair. |
| `skins/msg_nr.png` | 448 × 154 | 3,148 | `e26c49e182f09de23300bd5de50ec67fa28a073f8392723a556b5bbe72f130e4` | Shorter normal-state rounded gradient message/dialog panel background. | Normal message panel; `msg.png` is a taller layout, not an `_ov`/`_dn` pair. |
| `skins/msg2_nr.png` | 400 × 340 | 22,718 | `af9809ab88af8613e73b0a03a78e82543bbc1db1ffb42592bb89b175c07ed297` | Secondary dialog background with patterned top header band and dark body. | Normal only; no named state pair. |

### Color picker and notification

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/color.png` | 173 × 173 | 19,782 | `7fedde9030d655d281554af548c5d7b0889233b6c23d0a7ff912e9127d51bddf` | HSV/rainbow color-wheel selector with black surround. | Single image; no state variants. |
| `skins/notify.png` | 180 × 180 | 3,927 | `1f05be9654b07ca3b20054fa7ee4f2c195f80c3fcadf5a8a29b7cbc5043dd9e4` | Rounded-square black RGBA overlay/background; opaque black interior with transparent anti-aliased corners. | Single image; no state variants. |

### Macro marker glyphs

`OemDrv.exe` references these four names together in the macro UI. Their filenames and pixel shapes are recorded below; the exact event semantics are not established.

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/mac_d.png` | 11 × 11 | 2,893 | `05f81f8a0fe1d06f26ea081140761f1e01d8029de0380167851f6d748e22affc` | Down-arrow macro marker glyph. | Marker family member; no state pair. |
| `skins/mac_m.png` | 11 × 11 | 247 | `770c8d0a859833a3d584f9cd5cf514c8c56cfd5eeee36ee7806ab80242f87197` | Full-size circular (11 px) macro marker glyph. | Marker family member; no state pair. |
| `skins/mac_t.png` | 11 × 11 | 2,945 | `22a6dec9f4fe9ec201673ec6812f50970803c9cb2394aebd28ec2cda54edf59c` | Circular macro marker glyph inset within an 11 × 11 canvas (9 px dot). | Marker family member; no state pair. |
| `skins/mac_u.png` | 11 × 11 | 2,895 | `6e86808e07d52a8923a24c1920d959eaf8e3cd71122cc98f8362fc2faa0d4d99` | Up-arrow macro marker glyph. | Marker family member; no state pair. |

### Power/battery indicators

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/power1.png` | 37 × 22 | 207 | `e6852e9af71794d4504b44a996210e6ae7e47f98758968de51b7a5f754f65046` | Battery indicator at charge level 1 (red low segment). | Level 1 of 4; separate states include `power_charging.png`, `power_empty.png`, `power_full.png`. |
| `skins/power2.png` | 37 × 22 | 213 | `153a2f0d8edea36aae02df71c71b65d7e67f76b868c890584721b4e787d3a453` | Battery indicator at charge level 2 (yellow segment). | Level 2 of 4. |
| `skins/power3.png` | 37 × 22 | 208 | `4f1929832279c92842483dbac89e9a0b93f235ef43ed4c357ef6318485c4bf0d` | Battery indicator at charge level 3 (light-green segment). | Level 3 of 4. |
| `skins/power4.png` | 37 × 22 | 189 | `619256c1edd742cb8b4a59a20e476ffe3baa39c741a1a4a636535f231efeb6ba` | Battery indicator at charge level 4 (full green). | Level 4 of 4; byte-identical to `skins/power_full.png`. |
| `skins/power_charging.png` | 37 × 22 | 443 | `338ea1282b43aa5a5d190089fcf262a5c6066ec09cd6290d43d12caa42814872` | Charging-state battery indicator with lightning/charging motif. | Charging state. |
| `skins/power_empty.png` | 37 × 22 | 3,042 | `bdcdbc9246e03502f38ec82c4b6ac753959cc034d3defcf4ba6ef972783b44e8` | Empty-battery indicator. | Empty state. |
| `skins/power_full.png` | 37 × 22 | 189 | `619256c1edd742cb8b4a59a20e476ffe3baa39c741a1a4a636535f231efeb6ba` | Full-battery indicator. | Full state; byte-identical to `skins/power4.png`. |

### Number icons

All twelve are 18 × 18 RGBA sprites with distinct SHA-256 values. `OemDrv.exe` loads them through `skins/number/number%d.png`.

| File | Dimensions (px) | Bytes | SHA-256 | Role | State / related variants |
|---|---:|---:|---|---|---|
| `skins/number/number1.png` | 18 × 18 | 4,017 | `850ffb493f2c2062b25b1acf271640df78487752d5fb0e9dcd946aad340ee53a` | Numbered badge/icon 1. | Set member 1 of 12. |
| `skins/number/number2.png` | 18 × 18 | 4,107 | `2b8a07a85e0b404845522fc6010f48512da4e1a2c5088eceb584551139946b93` | Numbered badge/icon 2. | Set member 2 of 12. |
| `skins/number/number3.png` | 18 × 18 | 4,095 | `04dbde81ae272e0f90fe97bb6583fe5df1a7e40a0d86f3912ece54189c23f861` | Numbered badge/icon 3. | Set member 3 of 12. |
| `skins/number/number4.png` | 18 × 18 | 4,098 | `362a53a0de08bc70e6beb79c635d243cdcbe3d0a906860f3fb73cb904c98640f` | Numbered badge/icon 4. | Set member 4 of 12. |
| `skins/number/number5.png` | 18 × 18 | 4,097 | `76fc4cf35832634e998d233bc90c38705b266d4c62ed4f0b66113fa5ec86b36d` | Numbered badge/icon 5. | Set member 5 of 12. |
| `skins/number/number6.png` | 18 × 18 | 4,106 | `bd69d96899a9e37ad735ad2d012f3faeb0f5cf597f040abdef3e0e3682e88b37` | Numbered badge/icon 6. | Set member 6 of 12. |
| `skins/number/number7.png` | 18 × 18 | 4,048 | `20b0ad8ccca3aa064e7b9d9792fac46888900bb0b8e15b814bde099127b41f89` | Numbered badge/icon 7. | Set member 7 of 12. |
| `skins/number/number8.png` | 18 × 18 | 4,107 | `41f652b0ad5ff889b715322a0625ff76832c3ab5c6aefa0ef8f0f7ff7baea6f1` | Numbered badge/icon 8. | Set member 8 of 12. |
| `skins/number/number9.png` | 18 × 18 | 4,086 | `f94d0b77a5ac333bc9143bf17b11d78d2b88757b2828ee1b5de7c4e85f2185ab` | Numbered badge/icon 9. | Set member 9 of 12. |
| `skins/number/number10.png` | 18 × 18 | 4,095 | `6b492eddd65f89a604d8b9217bcfeb19f8beb74763534dd0e9ab24534a7aced1` | Numbered badge/icon 10. | Set member 10 of 12. |
| `skins/number/number11.png` | 18 × 18 | 4,027 | `e22a8e66e1bec322cdcda4781c7b3be6ee1d038a16610f1036b77a3f4a98225e` | Numbered badge/icon 11. | Set member 11 of 12. |
| `skins/number/number12.png` | 18 × 18 | 4,143 | `d22ea3be050cdd9bb4fe0e20be82b683d86ac540e2ff9db8e6ce9c5659f06826` | Numbered badge/icon 12. | Set member 12 of 12. |
