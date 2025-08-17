from serial import Serial
import argparse
import time

parser = argparse.ArgumentParser()

parser.add_argument('-p', type=str, default='/dev/ttyACM0', help='Serial port')
parser.add_argument('-f', type=str, default='', help='File to send')

args = parser.parse_args()

with Serial(args.p, 115200) as ser:
    time.sleep(2)
    ser.write(b'\x02\x02\x02')
    with open(args.f, 'rb') as f:
        data = f.read()

    ser.write(data)

    ser.write(b'\x03\x03\x03')

print('Done')
