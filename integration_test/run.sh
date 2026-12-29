#!/bin/sh
# Against the blood_code that runs here (first: make run).
set -e
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/blood:$PATH"
mkdir -p target
blood build code_check.main -o target/code_check
exec target/code_check
