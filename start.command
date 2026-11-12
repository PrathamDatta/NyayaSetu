#!/usr/bin/env bash
cd "$(dirname "$0")"
command -v python3 >/dev/null && python3 start.py || python start.py
