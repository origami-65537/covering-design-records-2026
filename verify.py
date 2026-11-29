#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import sys
from itertools import combinations

def load(path):
    rows=[tuple(sorted(map(int,line.split()))) for line in open(path) if line.strip()]
    return rows

def verify(v,k,t,path):
    blocks=load(path)
    assert all(len(b)==k for b in blocks), 'wrong block size'
    assert all(all(1<=x<=v for x in b) for b in blocks), 'point out of range'
    assert len(set(blocks))==len(blocks), 'duplicate blocks'
    covered=set()
    for b in blocks:
        covered.update(combinations(tuple(x-1 for x in b),t))
    missing=[tuple(x+1 for x in u) for u in combinations(range(v),t) if u not in covered]
    print(f'C({v},{k},{t}) with {len(blocks)} blocks: ' + ('VALID' if not missing else f'INVALID, missing {len(missing)}'))
    if missing:
        print('first missing:',missing[:10])
        return 1
    return 0

if __name__=='__main__':
    v,k,t=map(int,sys.argv[1:4])
    sys.exit(verify(v,k,t,sys.argv[4]))
