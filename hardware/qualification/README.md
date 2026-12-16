# Hardware qualification

This directory records the current evidence and safe discovery plan for the Indosat HiFiAir HKM0127+ / PBF3i_N11.

## Current confidence

- Board identifier PBF3i_N11: observed in recovered device/firmware context.
- Firmware family PBF3i_RF31_HKM0127_V002: observed string; provenance and exact release lineage need confirmation.
- ASR1803 / PXA1803 family: high-confidence platform identification, but exact silicon stepping/package is not verified.
- Modem identity ASR / Nezha_MIFI, revision 1.057.072: observed.
- LTE Cat.4: current evidence indicates LTE Cat.4, not 5G.

## Unknowns blocking firmware work

- PCB revision, RAM and flash part numbers/geometry.
- Partition map, boot chain, signed-image requirements and recovery mode.
- Wi-Fi chipset, bus, driver, calibration and regulatory data.
- Internal modem-control path and exact AT command interface.
- Board-specific kernel/device tree and complete Buildroot external tree.

## Safety rules

All discovery is read-only. Do not factory reset, write partitions, alter IMEI, erase calibration/NVRAM, change bootloader state, or flash an image. Preserve the current SIM-unlock state and working connectivity. Do not upload stock dumps or vendor firmware to public issues.

See DEVELOPMENT_STATUS.md, RESEARCH_FINDINGS.md and board/pbf3i_n11/PORTING_GATES.md.
