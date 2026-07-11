import zlib

file_name = 'tundra-tracker_application_v1632556731'

fw_blob = open(f"{file_name}_uncompressed.fw", 'rb')
uncompressed_data = fw_blob.read()
fw_blob.close()

with open(f"firmware_repacked.fw", 'wb') as f:
    data = zlib.compress(uncompressed_data, level=9)
    f.write(data)
    f.close()