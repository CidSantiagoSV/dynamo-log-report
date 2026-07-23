#!/usr/bin/env bash
set -euo pipefail

pytest /tests/test_outputs.py \
    --ctrf /tmp/ctrf.json \
    -v \
    && RESULT=1 || RESULT=0

cp /tmp/ctrf.json /logs/verifier/ctrf.json 2>/dev/null || true
echo "$RESULT" > /logs/verifier/reward.txt
exit 0
