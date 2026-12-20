# Cyberdeckie OS config

Raspberry Pi OS Lite config that makes the Cyberdeckie hardware work on a Pi Zero 2 W: the ST7796S screen, the 40-key matrix keyboard, the shutdown button and the serial debug header. Everything runs on stock kernel drivers (no custom kernel modules).

> Not tested on real hardware yet (PCB not built). Expect to tweak the display init (colours/rotation) in build week.

## Files

| File | What it does |
| --- | --- |
| `config.txt` | Lines appended to `/boot/firmware/config.txt`: SPI display, keyboard overlay, shutdown button, UART |
| `cyberdeckie-keypad.dts` | Device-tree overlay for the 4x10 key matrix (`gpio-matrix-keypad` driver) |
| `st7796s.txt` | Display init sequence, compiled to `/lib/firmware/cyberdeckie-st7796s.bin` for the `panel-mipi-dbi` driver |
| `cmdline-additions.txt` | Rotates the text console to landscape |
| `keyd/default.conf` | Fn layer (numbers, arrows, symbols) using [keyd](https://github.com/rvaiya/keyd) |
| `setup.sh` | Installs all of the above |

## Install

1. Flash **Raspberry Pi OS Lite (64-bit)** with Raspberry Pi Imager. Set a username, Wi-Fi and enable SSH in the Imager settings.
2. Boot the Pi, SSH in (or use the serial header, 115200 baud), and copy this `firmware` folder over.
3. Run:
   ```
   cd firmware
   sudo ./setup.sh
   sudo reboot
   ```
4. After the reboot the login prompt should appear on the 3.5" screen and the keyboard should type.

## Pin map (BCM GPIO, from the PCB)

| Function | GPIO | Header pin |
| --- | --- | --- |
| LCD MOSI / SCK / CS | 10 / 11 / 8 | 19 / 23 / 24 |
| LCD DC / RST / Backlight | 25 / 24 / 18 | 22 / 18 / 12 |
| ROW0–ROW3 | 5, 6, 13, 19 | 29, 31, 33, 35 |
| COL0–COL9 | 4, 12, 16, 17, 20, 21, 22, 23, 26, 27 | 7, 32, 36, 11, 38, 40, 15, 16, 37, 13 |
| Shutdown button | 3 | 5 |
| UART TX / RX | 14 / 15 | 8 / 10 |

## Keyboard layout

Row 0 is the row nearest the Pi header; column 0 is the J5 (left) end.

```
 Q     W     E     R     T     Y     U     I     O     P
 A     S     D     F     G     H     J     K     L     Bksp
 Shift Z     X     C     V     B     N     M     .     Enter
 Ctrl  Alt   Tab   Esc   Space Space Fn    ,     -     /
```

Hold **Fn** for: `1`–`0` on the top row, arrows on H J K L, `;` `'` `[` `]` `\` on A S D F G, `=` and `` ` `` on Z X, `<` `>` `+` `|` on , . - /, `~` on Esc, Delete on Bksp.

## Troubleshooting

- **Screen stays white/black:** check `dmesg | grep -i mipi`. Make sure `/lib/firmware/cyberdeckie-st7796s.bin` exists.
- **Colours look wrong (red/blue swapped):** in `st7796s.txt` change `0x36 0x48` to `0x36 0x40`, rebuild the `.bin`, reboot.
- **Colours inverted (negative image):** change `0x21` to `0x20` near the end of `st7796s.txt`.
- **Console on the wrong screen:** add `fbcon=map:1` to `cmdline.txt`.
- **Console upside down:** change `fbcon=rotate:1` to `fbcon=rotate:3`.
- **Keys not working:** `sudo evtest` and pick "cyberdeckie-keypad" to see if presses arrive. If every key reads pressed, swap the GPIO flags in the overlay (`0x11` → `0x10` on rows, `0x01` → `0x00` on cols) and add `gpio-activelow;`.
- **Bigger/smaller console text:** `sudo dpkg-reconfigure console-setup` (Terminus 8x14 gives 60 × 22 characters).
