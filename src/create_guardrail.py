import argparse
import json
import sys
import os

import boto3
from botocore.exceptions import ClientError

def load_policy(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def create_or_update_guardrail(region: str, policy_path: str):
    bedrock = boto3.client("bedrock", region_name=region)

    policy = load_policy(policy_path)
    name = policy.get("name", "demo-guardrail")

    try:
        resp = bedrock.list_guardrails(maxResults=50)
        existing = next((g for g in resp.get("guardrails", []) if g.get("name") == name), None)
    except ClientError as e:
        print(f"[!] Error listing guardrails: {e}", file=sys.stderr)
        sys.exit(1)

    if existing:
        guardrail_id = existing["guardrailId"]
        try:
            update = bedrock.update_guardrail(
                guardrailId=guardrail_id,
                description=policy.get("description", ""),
                contentPolicy=policy.get("contentPolicy", {}),
                sensitiveDataPolicy=policy.get("sensitiveDataPolicy", {}),
                topicPolicy=policy.get("topicPolicy", {}),
            )
            version = update.get("version", "1")
            print(json.dumps({"GuardrailId": guardrail_id, "Version": version}))
        except ClientError as e:
            print(f("[!] Error updating guardrail: {e}"), file=sys.stderr)
            sys.exit(2)
    else:
        try:
            create = bedrock.create_guardrail(
                name=name,
                description=policy.get("description", ""),
                contentPolicy=policy.get("contentPolicy", {}),
                sensitiveDataPolicy=policy.get("sensitiveDataPolicy", {}),
                topicPolicy=policy.get("topicPolicy", {}),
            )
            guardrail_id = create["guardrailId"]
            version = create.get("version", "1")
            print(json.dumps({"GuardrailId": guardrail_id, "Version": version}))
        except ClientError as e:
            print(f("[!] Error creating guardrail: {e}"), file=sys.stderr)
            sys.exit(3)

def delete_guardrail(region: str, guardrail_id: str):
    bedrock = boto3.client("bedrock", region_name=region)
    try:
        bedrock.delete_guardrail(guardrailId=guardrail_id)
        print(f'{{"Deleted": "{guardrail_id}"}}')
    except ClientError as e:
        print(f("[!] Error deleting guardrail: {e}"), file=sys.stderr)
        sys.exit(4)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Create/Update/Delete Bedrock Guardrail")
    p.add_argument("--region", default=os.environ.get("AWS_REGION", "us-east-1"))
    p.add_argument("--policy", default="policies/guardrail.json")
    p.add_argument("--delete", action="store_true")
    p.add_argument("--guardrail-id", default="")
    args = p.parse_args()

    if args.delete:
        if not args.guardrail_id:
            print("[!] --guardrail-id is required with --delete", file=sys.stderr)
            sys.exit(1)
        delete_guardrail(args.region, args.guardrail_id)
    else:
        create_or_update_guardrail(args.region, args.policy)