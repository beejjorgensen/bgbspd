#!/usr/bin/env python

import sys

MAX_LINE_LEN = 75

def countbacktick(s):
    count = 0

    for c in s.strip():
        if c != '`':
            break
        count += 1

    return count

if len(sys.argv) < 2:
    infilenames = ['-']
else:
    infilenames = sys.argv[1:]

for n in infilenames:
    if n == '-':
        infile = sys.stdin
    else:
        infile = open(n)

    in_code = False
    old_count = 3 
    
    for linenum, line in enumerate(infile):
        if line[-1] == '\n': line = line[:-1]

        c = countbacktick(line)

        if c >= old_count:
            in_code = not in_code
            old_count = c
            continue

        if in_code:
            if len(line) > MAX_LINE_LEN:
                print(f"{n}: line {linenum+1} greater than {MAX_LINE_LEN} characters")
                print(f"{line}")
                


        


