#!/usr/bin/env bash
set -euo pipefail

REGION="${AWS_REGION:-us-east-1}"
POLICY_FILE="policies/guardrail.json"

echo "[*] Creating or updating Bedrock Guardrail in region: $REGION"

python3 src/create_guardrail.py --region "$REGION" --policy "$POLICY_FILE"