#!/usr/bin/env bash
# Run in a scratch copy of census/. Extract only the pinned release.
set -euo pipefail
if [[ ! -f plantri58.tar.gz ]]; then
    curl -fsSL https://users.cecs.anu.edu.au/~bdm/plantri/plantri58.tar.gz -o plantri58.tar.gz
fi
echo 'e78a944116fec9f2c9f5e484206276cc2b0043bae803e9815f4b2683614629b8  plantri58.tar.gz' | sha256sum -c
tar -xzf plantri58.tar.gz
