from collections import Counter
from math import prod
import argparse

if __name__ == "__main__":
    """
    Answer1: python3 main.py input.txt
    Answer2: python3 main.py input.txt --bottom3 
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("fname")
    parser.add_argument("--bottom3", action="store_true")
    args = parser.parse_args()

    
    
    ctr = Counter()
    with open(args.fname, 'r') as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            ctr[line] += 1

    ctr_sorted = sorted([(int(k),v) for k,v in ctr.items()], key = lambda x : -x[1], reverse=args.bottom3)
    ans = prod([k[0] for k in ctr_sorted[:3]])
    print(f'answer: {ans}')