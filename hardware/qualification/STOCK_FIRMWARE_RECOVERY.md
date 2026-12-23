# Stock firmware recovery and image-analysis status

## Known metadata (not a recovered binary)

A prior engineering record identifies the following sample:

- Filename: PBF3i_RF31_HKM0127_V002_2025-07-17-11-29-14.bin
- Reported size: 7,544,832 bytes
- Reported SHA-256: 5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D
- Reported board: PBF3i_N11
- Reported platform family: PXA1803
- Reported family string: MIFI3_CP53

These values are historical metadata only. The binary itself was not found in the accessible repository tree or the prior Library search, and the hash has not been recomputed in this phase. The binary's version spelling V002 versus the device UI's reported VO02 is unresolved.

## Recovery decision

1. Obtain the exact original vendor update file from a legitimate source or the device's supported export mechanism, if one exists.
2. Preserve the original bytes unchanged and calculate SHA-256 locally.
3. Confirm board/version metadata and compare it with the device's displayed version.
4. Inspect file structure offline only; do not modify or repack it.
5. Determine whether the file is a full image or only an update payload.
6. Identify signature verification, partition layout, boot chain and recovery procedure.
7. Obtain a separate complete stock backup using a documented, non-destructive method before any future write operation.
8. Independently verify the backup and rehearse recovery on a separate recoverable unit.

## Current no-go

No stock binary, complete backup, partition map, verified recovery path or signing policy is currently available. Therefore no root method, custom image or flashing instructions are authorized. Do not infer that a firmware update file is a complete backup. Preserve modem calibration, IMEI, NVRAM, SIM-unlock state and the current working firmware.
