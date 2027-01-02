#!/usr/bin/env bash
# The main work in the happ, on the real server, off the screen. PICTURES=<folder> keeps what it saw
set -e
cd "$(dirname "$0")/.."
bin=${PATH_BIN:-$HOME/hero/bin}
make --no-print-directory -C ../blood_lib build-mcp
integration_test/happ_test.py $bin/hnav ${PICTURES:-}
