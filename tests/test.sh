#!/bin/bash
# Harbor TB2 verifier:
#   - Plain-text reward at /logs/verifier/reward.txt (1 = pass, 0 = fail).
#   - Structured pytest report (CTRF) at /logs/verifier/ctrf.json.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA \
  --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
