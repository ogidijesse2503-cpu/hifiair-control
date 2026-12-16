# PBF3i_N11 porting gates

No custom image may be built for device use or flashed until every gate below is independently evidenced.

1. Exact PCB revision and component population documented.
2. RAM/flash manufacturer, part number, geometry and bus confirmed.
3. Full stock backup acquired, hashed and independently verified.
4. Bootloader, partition map, image format, signature policy and recovery path documented.
5. Wi-Fi chipset, driver, firmware and calibration handling identified.
6. Modem-control path identified without disturbing the existing data connection.
7. Board-specific kernel configuration/device tree and Buildroot external tree reviewed.
8. Reproducible build and image structure checks pass.
9. Recovery procedure rehearsed on a separate recoverable unit.
10. LTE, SIM, Wi-Fi, LAN, USSD and rollback regression plan approved.

Until then, use mock mode and read-only probes only. No-go means no flashing.
