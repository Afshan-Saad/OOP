#!/usr/bin/env bash
# Run the project on Unix-like shells
if command -v python3 >/dev/null 2>&1; then
  python3 -m oop_demo.main
elif command -v python >/dev/null 2>&1; then
  python -m oop_demo.main
else
  echo "Python not found. Install from https://python.org"
  exit 1
fi
