#!/usr/bin/env bash
# Open the happ of this checkout in hnav. The server must run: make run
set -e
cd "$(dirname "$0")/.."
bin=${PATH_BIN:-$HOME/hero/bin}
$bin/hnav --app services/hero_code/happs2/code
