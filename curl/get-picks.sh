#!/usr/bin/env bash
set -euo pipefail

: "${POWERHOUSE_API_KEY:?Set POWERHOUSE_API_KEY in your server environment}"

API_BASE_URL="${POWERHOUSE_API_BASE_URL:-https://www.powerhouseaffiliates.com/api/v1}"

curl --fail-with-body \
  --header "Authorization: Bearer ${POWERHOUSE_API_KEY}" \
  --header "Accept: application/json" \
  "${API_BASE_URL}/picks?sport=Soccer&status=upcoming&limit=10"
