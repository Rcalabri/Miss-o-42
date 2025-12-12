#!/usr/bin/env python3

import sys

def downcase_all(*input_string: str) -> str:
    for s in input_string:
        print(s.lower())

if len(sys.argv) < 2:
    print("NONE")
else:
    downcase_all(*sys.argv[1:])