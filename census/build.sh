#!/bin/bash
set -eu
cd "$(dirname "$0")"
tar -xzf ../references/study/census/plantri58.tar.gz plantri58/plantri.c
echo "3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  plantri58/plantri.c" | sha256sum -c
gcc -O3 -march=native -DMAXN=25 -I. -DPLUGIN=core.c -o cores plantri58/plantri.c
