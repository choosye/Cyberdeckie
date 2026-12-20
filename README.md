# Cyberdeckie
Half Life Hack Club Week 5 - Cyberdeckie

<img width="1200" height="1360" alt="cyberdeckie_mockup" src="https://github.com/user-attachments/assets/aaae39b8-8bc9-4540-aa0e-8ee3f4b06cdd" />

*Concept mockup*

## What it is 
A clamshell handheld Linux terminal built around a Raspberry Pi Zero 2 W, with a 3.5" screen, a 40-key keyboard and its own rechargeable battery. Made for Hack Club Half Life, Week 5 :)

## Why?
Made for Half Life Week 5, a freestyle project! Tried to apply what I've learnt from the previous 4 weeks in this big project :)

## What it does
- Raspberry Pi Zero 2 W running Linux, mounted like a HAT on a 2×20 socket
- 3.5" ST7796 IPS display (480×320) over SPI, connected by a 14-pin FPC cable
- 40-key (4×10) matrix keyboard with a diode on every key
- USB-C charging with power-path (it can run while charging)
- 1S LiPo battery boosted to a steady 5 V
- Power slide switch + safe-shutdown button
- 3 status LEDs (charging, USB connected, power)
- Serial debug header for when the screen/keyboard aren't working yet

## How it works
Power: USB-C (5.1k CC resistors) → BQ24074 charger/power-path → VSYS → TPS61023 boost → +5 V for the Pi and display. The slide switch controls the boost converter's EN pin.

Display: SPI0 (MOSI, SCLK, CE0) plus DC, RST and a backlight PWM pin. The module has its own backlight transistor.

Keyboard: 4 rows × 10 columns on GPIOs, active-low, with 1N4148W diodes (cathode toward the column) so pressing multiple keys doesn't cause ghosting.

Shutdown button: on GPIO3, which can both trigger a safe shutdown and wake the Pi (dtoverlay=gpio-shutdown).

Serial debug (J1): UART TX/RX/GND for a USB-serial adapter.

## PCB
<img width="741" height="536" alt="Screenshot 2026-11-14 at 12 39 57 AM" src="https://github.com/user-attachments/assets/d3b179cd-85ac-4ebe-9d6a-483ef232a0d9" />

## CAD Enclosure
<img width="2940" height="1512" alt="Cyberdeckie v2" src="https://github.com/user-attachments/assets/e16c796c-ff5e-4054-825b-4597fb4b7640" />

## Hardware
| Part | Notes |
|---|---|
| Raspberry Pi Zero 2 W | Runs Linux; plugs in under the PCB on a 2×20 female socket |
| 3.5" ST7796 IPS SPI display (320×480) | Connects to the PCB with a 14-pin 0.5 mm FPC cable (J5) |
| BQ24074 | USB-C LiPo charger with power-path, so it runs while charging |
| TPS61023 + 1 µH inductor | Boosts the battery voltage to a steady 5 V |
| 1S LiPo, 2000 mAh (103450) | JST-PH connector |
| 40 × TS-1187A tactile switches + 1N4148W diodes | 4×10 key matrix |
| MSK12C02 slide switch | Power on/off |
| Tactile switch (SW1) | Shutdown / wake button |
| 3 × 0603 LEDs | Charging (red), USB (green), power (blue) |
| 3-pin header (J1) | Serial debug |

Full parts list with links: [BOM.csv](BOM.csv)

## Wiring
| Signal | GPIO | Pi header pin |
|---|---|---|
| LCD MOSI / SCK / CS | 10 / 11 / 8 | 19 / 23 / 24 |
| LCD DC / RST / Backlight | 25 / 24 / 18 | 22 / 18 / 12 |
| Keyboard rows (ROW0–3) | 5, 6, 13, 19 | 29, 31, 33, 35 |
| Keyboard columns (COL0–9) | 4, 12, 16, 17, 20, 21, 22, 23, 26, 27 | 7, 32, 36, 11, 38, 40, 15, 16, 37, 13 |
| Shutdown button | 3 | 5 |
| UART TX / RX | 14 / 15 | 8 / 10 |
| 5 V / GND | – | 2, 4 / 6, 9, 14, 20, 25, 30, 34, 39 |

## Firmware
The Pi runs Raspberry Pi OS Lite. The config in [Firmware/](Firmware/) sets up the screen, keyboard, shutdown button and serial port using Linux's built-in drivers. To install:
1. Flash Raspberry Pi OS Lite (64-bit) with Raspberry Pi Imager
2. Copy the `Firmware` folder to the Pi
3. Run `sudo ./setup.sh` and reboot

Keyboard layout and troubleshooting are in [Firmware/README.md](Firmware/README.md).

## Software & Tools
- KiCad - Schematic and PCB design
- Fusion - Enclosure CAD
- Raspberry Pi OS Lite - Operating system
- keyd - Fn layer for the keyboard

## Repository Contents
- [PCB/](PCB/) - KiCad schematic and PCB design files
- [Hardware/](Hardware/) - Enclosure CAD files (.f3d, .step, .stl)
- [Firmware/](Firmware/) - Raspberry Pi OS config
- [BOM.csv](BOM.csv) - Bill of materials
- [JOURNAL.md](JOURNAL.md) - Design journal
