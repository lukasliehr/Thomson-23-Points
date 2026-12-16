#!/bin/bash
# Default entry point for the complete verification.
set -euo pipefail
cd "$(dirname "$0")"
exec bash parallel.sh
