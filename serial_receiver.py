from serial import Serial
import argparse

parser = argparse.ArgumentParser(description='Serial receiver')
parser.add_argument('-p', '--port', help='Serial port')
parser.add_argument('-o', '--output', help='Output file')

args = parser.parse_args()

writing = False

with Serial(args.port, 115200) as ser:
    with open(args.output, 'wb') as f:
        file_data = b''
        while True:
            last_bytes = ser.read(ser.in_waiting)
            file_data += last_bytes
            if file_data.endswith(b'\x02\x02\x02'):
                file_data = b''
                writing = True
                continue
            print(f'{file_data}\u001b[K', end='\r')
            if writing and len(last_bytes) != 0 and last_bytes[-1] != b'\x03':
                f.write(last_bytes)
            if file_data.endswith(b'\x03\x03\x03'):
                break
        f.seek(0, 0)
        f.truncate()
        f.write(file_data[:-3])
print()
