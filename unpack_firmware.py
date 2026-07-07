import zlib

file_name = 'tundra-tracker_application_v1632556731'

fw_blob = open(f"{file_name}.fw", 'rb')
compressed_data = fw_blob.read()
fw_blob.close()

with open(f"{file_name}_uncompressed.fw", 'wb') as f:
    data = zlib.decompress(compressed_data)
    f.write(data)
    f.close()