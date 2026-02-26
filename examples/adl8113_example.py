# Copyright (C) 2024-2026 Analog Devices, Inc.
#
# SPDX short identifier: ADIBSD

import adi

dev = adi.adl8113(uri="serial:/dev/ttyACM1,115200,8N1")

print("Available modes:", dev.mode_available)
print("Current mode:", dev.mode)

try:
    while True:
        mode = input("\nEnter mode (or 'q' to quit): ").strip()
        if mode == "q":
            break
        try:
            dev.mode = mode
            try:
                gain = dev.hardwaregain
            except Exception:
                gain = "N/A (no gain configured for this mode)"
            print(f"Mode: {dev.mode} | Hardwaregain: {gain}")
        except Exception as e:
            print(f"Error: {e}")
except KeyboardInterrupt:
    pass
