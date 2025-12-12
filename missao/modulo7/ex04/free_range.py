#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("None")
else:
    try:
        num1 = int(sys.argv[1])
        num2 = int(sys.argv[2])
        
        if num1 < num2:
            nums = [str(i) for i in range(num1, num2 + 1)]
            print("[" + ", ".join(nums) + "]")
        else:
            print("None")
    except ValueError:
        print("None")
