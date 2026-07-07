#!/usr/bin/env python3
import sys
import time
import signal

import hid  # pip install hid

VENDOR_ID = 0x28DE
PRODUCT_ID = 0x2300
TARGET_USAGE_PAGE = 0xFF00
TARGET_USAGE = 0x0001
TARGET_INTERFACE_NUMBER = 3
REPORT_LEN = 64
INPUT_REPORT_ID = 0x76

def find_debug_interface_path():
    """Find the HID path for interface MI_03 (the debug interface)."""
    all_devices = hid.enumerate(VENDOR_ID, PRODUCT_ID)
    usage_matches = [
        d for d in all_devices
        if d.get("usage_page") == TARGET_USAGE_PAGE and d.get("usage") == TARGET_USAGE
    ]

    if not usage_matches:
        print("No interfaces with usage_page 0xFF00 found.")
        for d in hid.enumerate(VENDOR_ID, PRODUCT_ID):
            print(f"  path={d.get('path')}  usage_page={hex(d.get('usage_page', 0))}  "
                  f"usage={hex(d.get('usage', 0))}  interface={d.get('interface_number')}")
        sys.exit(1)

    debug_matches = [
        d for d in usage_matches
        if d.get("interface_number") == TARGET_INTERFACE_NUMBER
    ]

    if not debug_matches:
        print(f"No interface_number {TARGET_INTERFACE_NUMBER} found. Candidates:")
        for d in usage_matches:
            print(f"  path={d.get('path')}  interface={d.get('interface_number')}")
        sys.exit(1)

    return debug_matches[0]["path"]


class LighthouseDebug:
    def __init__(self):
        self.device = None
        self.running = False
        self._seq = 0

    def open(self):
        path = find_debug_interface_path()
        print(f"Opening: {path}")
        self.device = hid.Device(path=path)
        print(f"Manufacturer: {self.device.manufacturer}")
        print(f"Product: {self.device.product}")
        print(f"Serial: {self.device.serial}")

    def close(self):
        if self.device:
            self.device.close()
            self.device = None

    def read_logs(self, duration_s=None, print_ascii=True):
        print("[*] Reading debug logs... (Ctrl+C to stop)")
        self.running = True

        start_time = time.time()
        log_buffer = bytearray()

        while self.running:
            if duration_s and (time.time() - start_time) > duration_s:
                break

            try:
                data = self.device.read(REPORT_LEN + 1, timeout=100)

                if not data:
                    continue

                if len(data) < 2:
                    continue

                report_id = data[0]
                payload_len = data[1]
                payload = data[2:]

                if report_id != INPUT_REPORT_ID:
                    print(f"[?] Unexpected report ID: 0x{report_id:02X}")
                    continue

                if payload_len > 64:
                    print(f"[?] Payload exceeds expected size of 64, discarding.")
                    continue

                # Check if payload contains data (not all zeros)
                if all(b == 0 for b in payload):
                    continue

                print(data.hex())

                if print_ascii:
                    log_buffer.extend(payload)

                    while b"\n" in log_buffer:
                        line, _, log_buffer = log_buffer.partition(b"\n")

                        print(
                            "[<] " +
                            line.decode("ascii", errors="replace").rstrip("\r")
                        )
                else:
                    print(f"[<] {payload.hex()}")

            except KeyboardInterrupt:
                print("\n[*] Stopping...")
                self.running = False
                break
            except Exception as e:
                print(f"[E] Error reading: {e}")
                time.sleep(0.1)

    def run(self):
        """Main loop: enable debug and stream logs."""
        self.open()

        def sigint_handler(signum, frame):
            print("\n[*] SIGINT received, shutting down...")
            self.running = False

        signal.signal(signal.SIGINT, sigint_handler)

        try:
            self.read_logs()

        finally:
            self.close()
            print("[*] Done.")


def main():
    logger = LighthouseDebug()
    logger.run()


if __name__ == "__main__":
    main()