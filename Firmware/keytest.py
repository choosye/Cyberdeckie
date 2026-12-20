#!/usr/bin/env python3
"""
Cyberdeckie key matrix tester.

Scans the 4x10 keyboard directly with GPIO and prints every key you press,
so you can check each switch and diode (and its solder joints) in build week
before setting up the real keyboard driver.

Run it BEFORE setup.sh (or with the `dtoverlay=cyberdeckie-keypad` line
commented out), because the keyboard driver and this script can't both use
the same pins:

    sudo apt install python3-gpiozero
    python3 keytest.py

Press Ctrl+C to stop. Keys you haven't pressed yet are listed at the end.
"""

import time
from gpiozero import DigitalInputDevice, DigitalOutputDevice

# BCM GPIO numbers, from the PCB (J2)
ROW_PINS = [5, 6, 13, 19]                                # ROW0..ROW3
COL_PINS = [4, 12, 16, 17, 20, 21, 22, 23, 26, 27]       # COL0..COL9

# Same layout as cyberdeckie-keypad.dts
LAYOUT = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L", "Bksp"],
    ["Shift", "Z", "X", "C", "V", "B", "N", "M", ".", "Enter"],
    ["Ctrl", "Alt", "Tab", "Esc", "Space1", "Space2", "Fn", ",", "-", "/"],
]

SCAN_DELAY = 0.0002   # time for a column to settle after it's pulled low
POLL_DELAY = 0.01     # 10 ms between full scans


def main():
    # Rows are inputs with pull-ups: they read low when a key connects them
    # to the column being scanned (diodes point from row to column).
    rows = [DigitalInputDevice(p, pull_up=True) for p in ROW_PINS]
    # Columns idle high; one at a time is pulled low to scan it.
    cols = [DigitalOutputDevice(p, active_high=False, initial_value=False)
            for p in COL_PINS]

    pressed = set()
    seen = set()
    print("Press keys (Ctrl+C to stop)...")

    try:
        while True:
            now = set()
            for c, col in enumerate(cols):
                col.on()                      # pull this column low
                time.sleep(SCAN_DELAY)
                for r, row in enumerate(rows):
                    if row.is_active:         # row pulled low = key pressed
                        now.add((r, c))
                col.off()                     # back to high

            for r, c in sorted(now - pressed):
                print(f"DOWN  row {r} col {c}  {LAYOUT[r][c]}")
            for r, c in sorted(pressed - now):
                print(f"up    row {r} col {c}  {LAYOUT[r][c]}")

            if len(now) > 3:
                print(f"  ({len(now)} keys at once - check for shorts)")

            seen |= now
            pressed = now
            time.sleep(POLL_DELAY)

    except KeyboardInterrupt:
        missing = [LAYOUT[r][c] for r in range(4) for c in range(10)
                   if (r, c) not in seen]
        print(f"\nTested {len(seen)}/40 keys.")
        if missing:
            print("Not pressed yet:", " ".join(missing))
        else:
            print("All 40 keys work!")


if __name__ == "__main__":
    main()
