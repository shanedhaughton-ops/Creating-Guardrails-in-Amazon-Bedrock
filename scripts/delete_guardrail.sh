#!/usr/bin/env bash
set -euo pipefail

REGION="${AWS_REGION:-us-east-1}"

if [ -z "${GUARDRAIL_ID:-}" ]; then
  echo "Set GUARDRAIL_ID environment variable to delete a specific guardrail."
  echo "Example: GUARDRAIL_ID=gr-abc123 python3 -m src.create_guardrail --delete --region us-east-1"
  exit 1
fi

python3 src/create_guardrail.py --delete --region "$REGION" --guardrail-id "$GUARDRAIL_ID"