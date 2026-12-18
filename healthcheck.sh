#!/usr/bin/env bash

URL="${1:-http://77.114.58.141:8000/ping}"
STATUS=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$URL")

if [ "$STATUS" -eq 200 ]; then
  echo "OK: $URL returned $STATUS"
  exit 0
else
  echo "DOWN: $URL returned $STATUS"
  exit 1
fi