#!/usr/bin/env bash
# 카메라와 API 키 없이 데모를 한 번에 실행한다. 사용법: ./demo.sh [--no-open]
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x .venv/bin/python ]; then
  PY=""
  for c in python3.13 python3.12 python3.11 python3.10 python3; do
    if command -v "$c" >/dev/null && "$c" -c 'import sys; sys.exit(not (3, 10) <= sys.version_info[:2] <= (3, 13))' 2>/dev/null; then
      PY=$c
      break
    fi
  done
  if [ -z "$PY" ]; then
    echo "Python 3.10~3.13이 필요합니다: https://www.python.org/downloads/"
    exit 1
  fi
  "$PY" -m venv .venv
fi

echo "패키지를 확인합니다. 처음에는 몇 분 걸릴 수 있습니다."
.venv/bin/python -m pip install -q --disable-pip-version-check -r requirements.txt
.venv/bin/python demo/demo.py "$@"
