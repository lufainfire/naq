import os
import sys

folder = sys.argv[1]
program = sys.argv[2]

import glob

infiles = sorted(glob.glob(f"{folder}/secret/*.in"))
outfiles = sorted(glob.glob(f"{folder}/secret/*.ans"))

infiles = [file for file in infiles if file.split('.')[-2].split('/')[-1].isdigit()]
outfiles = [file for file in outfiles if file.split('.')[-2].split('/')[-1].isdigit()]

print(outfiles)

for i in range(min(len(infiles), len(outfiles))):
    os.system(f"python {program} < {infiles[i]} > {infiles[i]}.myout")
    diff = os.system(f"diff {infiles[i]}.myout {outfiles[i]}")
    if diff == 0:
        print(f"Test case {i+1}: Passed")
    else:
        print(f"You suck at test case {i+1}")