# API Reference - Extracting Iot Firmware For Analysis

## Hardware access

```text
1. Identify UART/JTAG headers on the PCB (visual inspection, continuity test).
2. Connect a USB-TTL adapter at 3.3V (never 5V unless confirmed).
3. Open a serial console: screen /dev/ttyUSB0 115200
4. Interrupt bootloader (often U-Boot) to get a shell or dump flash.
```

## Dump flash

```bash
# SPI flash with flashrom
flashrom -p ch341a_spi -r firmware.bin

# eMMC with a reader
dd if=/dev/sdb of=emmc.img bs=4M status=progress

# U-Boot: dump from the bootloader prompt
md.b 0x80000000 0x1000000
```

## Unpack

```bash
binwalk -e firmware.bin
binwalk -Me firmware.bin     # recursive
unsquashfs squashfs-root.sqfs
```
