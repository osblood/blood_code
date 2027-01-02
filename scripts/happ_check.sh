#!/usr/bin/env bash
# Is every screen of the happ right, without opening it
set -e
cd "$(dirname "$0")/.."
bin=${PATH_BIN:-$HOME/hero/bin}
$bin/hnav --check services/hero_code/happs2/code
