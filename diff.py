import argparse
from scipy.spatial.distance import hamming

parser = argparse.ArgumentParser()

parser.add_argument('-f1', type=str, default='', help='File 1')
parser.add_argument('-f2', type=str, default='', help='File 2')

args = parser.parse_args()

with open(args.f1, 'r') as f:
    d1 = list(f.read())

with open(args.f2, 'r') as f:
    d2 = list(f.read())

print(f'Hamming distance: {hamming(d1, d2)}')