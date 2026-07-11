# Lighthouse Tracker Firmware Configuration Parameters

The following configuration parameters have been extracted from `tundra-tracker_application_v1632556731.fw` (SHA256: c36d1bdc1d440718e7294865734cd3504e9d5e6e2fabf463eb512e948715db8b) firmware. These properties can be set within the `firmware_config` section of the JSON file.

## Power & Battery Management

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `battery_manager` | int | Battery manager module enable | — | Master switch |
| `batt_auto_off_disable` | int | Disable auto-shutdown on low battery | `0` | `1` = disable |
| `batt_percentage_auto_off` | int | Auto-shutdown battery % threshold | — | |
| `batt_percentage_critical` | int | Critical battery % threshold | `1` | |
| `battery_mv_minimum` | int | Minimum operating voltage (mV) | `3600` / `3400` | HW-dependent |
| `battery_mv_critical` | int | Critical battery voltage (mV) | `3300` / `3100` | HW-dependent |
| `charge_voltage_limit_mv` | int | Charging voltage limit (mV) | — | |
| `recharge_voltage_mv` | int | Recharge threshold (mV) | — | |
| `charge_current_ma` | int | Default charge current (mA) | — | |
| `charge_current_low_temp_ma` | int | Low-temp charge current (mA) | — | |
| `charge_current_high_temp_ma` | int | High-temp charge current (mA) | `102` | |
| `charge_current_nominal_usb_ma` | int | USB nominal charge current (mA) | — | |
| `charge_current_nominal_ac_ma` | int | AC nominal charge current (mA) | — | |
| `charge_term_current_ma` | int | Charge termination current (mA) | — | |
| `sys_min_voltage_mv` | int | System minimum voltage (mV) | — | |
| `charging_low_temp_threshold_c` | int | Low-temp charging threshold (°C) | `-274` | |
| `charging_high_temp_threshold_c` | int | High-temp charging threshold (°C) | `38` | |
| `use_bq72xxx_ext_ts` | int | Enable external temp sensor (BQ72xxx) | `0` | |
| `bq27421_design_capacity` | int | BQ27421 fuel gauge design capacity | `550` | mAh |
| `bq27421_design_energy` | int | BQ27421 fuel gauge design energy | `2035` | mWh |
| `bq27421_terminate_voltage` | int | BQ27421 termination voltage | `3100` | mV |
| `bq27421_taper_rate` | int | BQ27421 charge taper rate | `43` | |
| `battery_transition_voltage` | float | Battery chemistry transition voltage | — | CI↔CV phase |
| `battery_ci_slope` | float | Coulomb integration slope | — | Charging profile |
| `battery_ci_offset` | float | Coulomb integration offset | — | Charging profile |
| `battery_cv_slope` | float | Constant voltage slope | — | Charging profile |
| `battery_cv_offset` | float | Constant voltage offset | — | Charging profile |

---

## ADC Calibration

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `hv_adc_gain` | float | High-voltage ADC gain multiplier | — | Battery/VSYS |
| `hv_adc_offset` | float | High-voltage ADC offset | — | |
| `lv_adc_gain` | float | Low-voltage ADC gain multiplier | — | Sensor rails |
| `lv_adc_offset` | float | Low-voltage ADC offset | — | |

---

## Button & Timing

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `power_on_button_press_ms` | int | Power-on button press duration (ms) | `650` | |
| `power_off_button_press_ms` | int | Power-off button press duration (ms) | `3000` | |
| `pairing_button_press_ms` | int | Pairing button press duration (ms) | `2000` | |

---

## System & Sleep States

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `debug` | int | Enable debug output/features | `0` | `1` = enabled |
| `fpga_variant` | int | FPGA hardware variant selector | `1` | |
| `spi_flash` | int | SPI flash configuration | — | |
| `sleep_mcu` | int | Allow MCU sleep state | `0` | |
| `sleep_timeout` | int | Idle duration before sleep | `0` | `0` = disabled |
| `bwd_config` | int | - | — | - |
| `user_data_erase_size` | int | User data erase block size | — | SPI flash sector |

---

## Radio / Wireless Communication

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `radio` | int | Radio module enable/disable | — | Master switch |
| `tx_power` | int | Radio transmit power level | `4` | |
| `prefer_wireless` | int | Prefer wireless over USB | `0` | |
| `wakeup_from_radio` | int | Wake MCU from radio events | `0` | |
| `no_route_timeout_sec` | int | No-route timeout (seconds) | `30` | |

---

## LED Control

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `led_driver_current_r` | int | Red LED drive current (mA) | `20` | |
| `led_driver_current_g` | int | Green LED drive current (mA) | `20` | |
| `led_driver_current_b` | int | Blue LED drive current (mA) | `20` | |
| `led_driver_current_w` | int | White LED drive current (mA) | `20` | |
| `led_driver_brightness_r` | int | Red LED brightness (0–100) | `100` | |
| `led_driver_brightness_g` | int | Green LED brightness (0–100) | `100` | |
| `led_driver_brightness_b` | int | Blue LED brightness (0–100) | `100` | |
| `led_driver_brightness_w` | int | White LED brightness (0–100) | `100` | |
| `led_color_blue` | int | Blue state color override | — | |
| `led_color_green` | int | Green state color override | — | |
| `led_color_orange` | int | Orange state color override | — | |
| `led_color_red` | int | Red state color override | — | |
| `led_color_white` | int | White state color override | — | |
| `system_led_index` | int | Primary system LED selection | `0` | |

---

## IMU / Motion Sensors

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `imu_rate` | int | IMU sampling rate | — | Hz |
| `imu_gyro_scale` | int | Gyroscope full-scale range | — | dps |
| `imu_accel_scale` | int | Accelerometer full-scale range | — | g |
| `imu_motion_threshold` | int | Motion detection threshold (raw) | `15` | Wake-on-motion |
| `imu_motion_rate` | float | IMU motion detection rate threshold | — | |

---

## Thumbstick / Analog Input

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `thumbstick` | int | Thumbstick input enable | `0` | |
| `thumbstick_rotation` | int | Rotation offset (degrees) | `0` | |
| `thumbstick_flip_x` | int | Invert X axis | `0` | |
| `thumbstick_flip_y` | int | Invert Y axis | `0` | |
| `thumbstick_deadzone_raw` | int | Raw ADC deadzone size | `0` | |
| `thumbstick_deadzone_pct` | float | Deadzone percentage | — | |
| `thumbstick_center_x` | int | Center X calibration | `0xFFFF` | Raw ADC |
| `thumbstick_center_y` | int | Center Y calibration | `0xFFFF` | Raw ADC |
| `thumbstick_min_x` | int | Minimum X boundary | — | Raw ADC |
| `thumbstick_max_x` | int | Maximum X boundary | — | Raw ADC |
| `thumbstick_min_y` | int | Minimum Y boundary | — | Raw ADC |
| `thumbstick_max_y` | int | Maximum Y boundary | — | Raw ADC |

---

## Trigger / Digital Input

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `trigger` | int | Trigger input enable | — | |
| `trigger_field_min` | int | Hall sensor lower boundary | `0xFFFF` | Raw |
| `trigger_field_max` | int | Hall sensor upper boundary | `0` | Raw |
| `trigger_report_tolerance` | int | Report tolerance threshold | `30` | |

---

## Trackpad / Touch Input

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `trackpad` | int | Trackpad input enable | — | |
| `trackpad_range_xmin` | int | X range minimum | — | |
| `trackpad_range_xmax` | int | X range maximum | — | |
| `trackpad_range_ymin` | int | Y range minimum | — | |
| `trackpad_range_ymax` | int | Y range maximum | — | |
| `trackpad_swap_xy` | int | Swap X/Y axes | — | |

---

## FSR (Force-Sensitive Resistor)

Calibration polynomial: `pressure = A·raw³ + B·raw² + C·raw + D`

| Key | Type | Function | Default (Thumb) | Default (Grip) |
|-----|------|----------|-----------------|----------------|
| `fsr` | int | FSR input enable | `0` | Master switch |
| `fsr_thumb_A` | float | Thumb FSR coefficient A | `loc_440CAC` | — |
| `fsr_thumb_B` | float | Thumb FSR coefficient B | `~0.82` | — |
| `fsr_thumb_C` | float | Thumb FSR coefficient C | `~0.12` | — |
| `fsr_thumb_D` | float | Thumb FSR coefficient D | `1.0` | — |
| `fsr_grip_A` | float | Grip FSR coefficient A | — | `loc_440CB0` |
| `fsr_grip_B` | float | Grip FSR coefficient B | — | `~0.78` |
| `fsr_grip_C` | float | Grip FSR coefficient C | — | `~0.15` |
| `fsr_grip_D` | float | Grip FSR coefficient D | — | `1.0` |

---

## Button Haptics

You can remap button haptics 0-8 with `button_haptics_{0-8}`

| Key Pattern | Type | Function | Default | Notes |
|-------------|------|----------|---------|-------|
| `button_haptics_0` | int | Haptics config for button 0 | `0` | TBD |
| `button_haptics_1` | int | Haptics config for button 1 | `0` | TBD |
| `button_haptics_2` | int | Haptics config for button 2 | `0` | TBD |
| `button_haptics_3` | int | Haptics config for button 3 | `0` | TBD |
| `button_haptics_4` | int | Haptics config for button 4 | `0` | TBD |
| `button_haptics_5` | int | Haptics config for button 5 | `0` | TBD |
| `button_haptics_6` | int | Haptics config for button 6 | `0` | TBD |
| `button_haptics_7` | int | Haptics config for button 7 | `0` | TBD |
| `button_haptics_8` | int | Haptics config for button 8 | `0` | TBD |

---

## Button Function

You can remap buttons 0-8 with `button_function_{0-8}`

| Key Pattern | Type | Function | Default | Notes |
|-------------|------|----------|---------|-------|
| `button_function_0` | string | Function mapping for button 0 | TBD | - |
| `button_function_1` | string | Function mapping for button 1 | TBD | - |
| `button_function_2` | string | Function mapping for button 2 | TBD | - |
| `button_function_3` | string | Function mapping for button 3 | TBD | - |
| `button_function_4` | string | Function mapping for button 4 | TBD | - |
| `button_function_5` | string | Function mapping for button 5 | TBD | - |
| `button_function_6` | string | Function mapping for button 6 | TBD | - |
| `button_function_7` | string | Function mapping for button 7 | TBD | - |
| `button_function_8` | string | Function mapping for button 8 | TBD | - |

---

## Remap Channel

You can remap channels between 0-31 with `remap_channel_{0-31}`.

| Key Pattern | Type | Function | Default | Notes |
|-------------|------|----------|---------|-------|
| `remap_channel_0` | int | Input remap for channel 0 | `0` | |
| `remap_channel_1` | int | Input remap for channel 1 | `1` | |
| `remap_channel_2` | int | Input remap for channel 2 | `2` | |
| ... | ... | ... | ... | |
| `remap_channel_31` | int | Input remap for channel 31 | `31` | |

---

## Sensors / Optical Tracking

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `sensor_variant` | int | Sensor hardware variant | — | |
| `sensor_edge_is_end` | int | Sensor edge-is-end config | — | |
| `sensor_active_high` | int | Sensor active-high polarity | — | |
| `sensor_pulse_off_beg` | int | Pulse-off begin boundary | — | |
| `sensor_pulse_off_end` | int | Pulse-off end boundary | — | |
| `sensor_enable` | int | Sensor enable | — | |
| `sensor_env_on_pin_a` | int | Environment data on pin A | `0` | |
| `sensor_scheduling` | int | Scheduled sensor processing | `0` | |
| `min_sensors_current_ma` | int | Minimum sensor current (mA) | `300` | |

---

## Haptics

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `haptics` | int | Haptics module enable | — | |

---

## Input Mapping

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `mapped_input` | int | Mapped input enable | `0` | |
| `mapped_input_mode_request` | int | Mapped input mode | `3` | |

---

## Legacy / Queue

| Key | Type | Function | Default | Notes |
|-----|------|----------|---------|-------|
| `lep_queue_filter` | int | LEP queue filter | `1` | |