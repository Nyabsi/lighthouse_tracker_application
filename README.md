# Lighthouse Tracker Application

This is an analysis of the `tundra-tracker_application_v1632556731.fw` (SHA256: c36d1bdc1d440718e7294865734cd3504e9d5e6e2fabf463eb512e948715db8b) firmware for [Tundra Tracker](https://www.eozvr.com/products/tundra-tracker).

> The file was obtained through SteamVR from `C:\Program Files (x86)\Steam\steamapps\common\SteamVR\drivers\tundra\resources\firmware`

## Understanding the firmware

The firmware has been compressed with zlib, in-order for us to load the file into IDA Pro or any other disassembler of your choice, please use the provided script at `scripts/unpack_firmware.py` to first unpack the file.

This firmware is ran on the Atmel ATSAMG55 inside the Tundra SIP and it is responsible for these following things:

- Power Management
    - Fuel Gauge, PMIC
- I2C communications
    - Radio, FPGA, IMU and other components
- GPIO communications
    - LED controllers, Buttons and additional extension ports
- USB controller

### USB interfaces

By default the device has 3 USB interfaces, however a fourth hidden one can be enabled from by toggling a debug flag in the JSON config, more on that later.

Each interface is responsible for:

- **IMU** — sends IMU data over the USB
- **Controller** — sends button presses and etc
- **Optical** — sends the optical data for the tracking
- **Debug** (disabled by default) — sends the same logs that usually would be routed to UART

### Supported hardware

The firmware can be interacted using the `lighthouse_watchman_update.exe` which allows us to configure the firmware to run with various of combinations of hardware. You can read more about that [here](https://tundra-labs.github.io/SteamVR_Documentation/hardware_id/).

However the firmware I've been looking at has support for these devices listed in no particular order:

- TL448K6D-VR Module
- TG0 ETEE
- ManusVR Pro Tracker
- JVC Kenwood HMD
- Bigleap
- Tundra Tracker

### Firmware configuration

The firmware has a lot of undocumented options for the `firmware_config` field in the JSON file which you can read more about [here](https://github.com/ValveSoftware/openvr/wiki/The-JSON-File-%28Lighthouse-Devices%29) and I've strive to document most of there on the `FIRMWARE_CONFIG.md` file in the root of this repository.

## Enabling hidden Debug mode

So, one of the more interesting things I found during digging of the firmware is that during the development of the firmware, the did bake an development mode into it, that can be used to see the firmware logs without having to solder any UART cables.

This could be pontentially used by people to debug faulty hardware and see indepth firmware logs instead of just an surface scratch from vrserver or other useless sources of log.

How do we enable it? Glad you asked.

We need to first use `lighthouse_console.exe` to download the current config, and then add this line to the config:

```jsonc
{
    // ...
    "firmware_config": {
        "debug": true,
        // ...
    }
    // ...
}
```

Once it is there you have to upload the modified config and reboot your tracker, then you can use `scripts/usb_debug.py` to read the logs, for it to work correctly.

Please ensure you have hid installed:

```bash
pip install hid
```

## Flashing custom firmware

So, I heard you want to flash firmware? Oh boy! Yer' in for the ride!

Okay so, let's assume you have modified the original binary, first we have to repack the firmware using `scripts/pack_firmware.py`

This is because the device only accepts zlib compressed firmware, common misconception with lighthouse devices is that the firmware is *signed*, yes it is signed but `lighthouse_watchman_update.exe` signs it for you the moment you attempt to flash the firmware.

Once you have done that follow the two step instructions below to flash your new modified firmware:

1. boot it into bootloader

```
lighthouse_watchman_update.exe -bw3
```

2. flash the new firmware to the application "partition" aka the Atmel ATSAMG55

```
lighthouse_watchman_update.exe -mw3 --via-bootloader --force-update --target=application tundra_charging_fix.fw
```