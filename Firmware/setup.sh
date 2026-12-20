#!/bin/bash
# Cyberdeckie OS setup for Raspberry Pi OS Lite (Bookworm or newer) on a Pi Zero 2 W.
# Run from this folder on the Pi:  sudo ./setup.sh   then reboot.
set -e
cd "$(dirname "$0")"

BOOT=/boot/firmware
[ -d "$BOOT" ] || BOOT=/boot

echo "[1/5] Installing tools"
apt-get update
apt-get install -y device-tree-compiler python3 git build-essential

echo "[2/5] Keyboard overlay"
dtc -@ -I dts -O dtb -o "$BOOT/overlays/cyberdeckie-keypad.dtbo" cyberdeckie-keypad.dts

echo "[3/5] Display init firmware"
if [ ! -f mipi-dbi-cmd ]; then
  curl -fsSL -o mipi-dbi-cmd https://raw.githubusercontent.com/notro/panel-mipi-dbi/main/mipi-dbi-cmd
fi
python3 mipi-dbi-cmd /lib/firmware/cyberdeckie-st7796s.bin st7796s.txt

echo "[4/5] config.txt and cmdline.txt"
if ! grep -q "Cyberdeckie additions" "$BOOT/config.txt"; then
  printf "\n" >> "$BOOT/config.txt"
  cat config.txt >> "$BOOT/config.txt"
fi
if ! grep -q "fbcon=rotate" "$BOOT/cmdline.txt"; then
  sed -i "1s/\$/ $(cat cmdline-additions.txt)/" "$BOOT/cmdline.txt"
fi

echo "[5/5] keyd (Fn layer)"
if ! command -v keyd >/dev/null; then
  apt-get install -y keyd || {
    rm -rf /tmp/keyd && git clone --depth 1 https://github.com/rvaiya/keyd /tmp/keyd
    make -C /tmp/keyd && make -C /tmp/keyd install
  }
fi
mkdir -p /etc/keyd
cp keyd/default.conf /etc/keyd/default.conf
systemctl enable keyd

echo "Done. Reboot to start using the screen and keyboard: sudo reboot"
