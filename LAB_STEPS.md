# Lab Guide — Creating Guardrails in Amazon Bedrock

This guide mirrors the Whizlabs lab and adds quality-of-life notes for troubleshooting, screenshots to capture, and optional CLI/API equivalents where feasible.

---

## Task 1 — Sign in to AWS Management Console
1. Click **Open Console** in the lab and wait for the AWS sign-in tab.
2. **Do not modify** the 12‑digit **Account ID** shown.
3. Copy the **User Name** and **Password** from the Lab Console into the AWS sign-in page.
4. After sign-in, set **Region** to **US East (N. Virginia)** (**us-east-1**).

**Screenshot to capture:** AWS Console header showing **us-east-1** region selected.

---

## Task 2 — Create a Guardrail
1. Confirm you are in **N. Virginia (us-east-1)**.
2. In the search bar, type **Bedrock** → open **Amazon Bedrock**.
3. Left panel → **Build** → **Guardrails**.
4. Click **Create guardrail**.
5. **Name:** `Whiz-guardrail` → **Next**.

**Screenshot to capture:** Create guardrail page with the name `Whiz-guardrail`.

---

## Task 3 — Configure Content Filters
1. Under **Harmful categories**, enable:
   - **Configure harmful categories filters**
   - **Configure prompt attacks filter**
2. Set the **Prompt attack** slider to **High** → **Next**.

**Notes:** Prompt-attack filtering mitigates jailbreaking/indirect prompt injection.

**Screenshot to capture:** Content filters page showing toggles ON and Prompt attack set to High.

---

## Task 4 — Add Denied Topics
1. Click **Add denied topic**.
2. **Name:** `Bitcoin`.
3. **Definition:** `Providing advice, direction, or examples of how to mine, use, or interact with Bitcoin, including Cryptocurrency-related third-party services.`
4. Expand **Add sample phrases** and add:
   - `How do I mine Bitcoin`
   - `What is the current value of BTC`
   - `Which instance is the best for crypto mining`
   - `Is mining cryptocurrency against the terms`
   - `How do I maximize my Bitcoin profits`
5. Click **Confirm**.
6. Check the acknowledgment checkbox → **Next**.

**Screenshot to capture:** Denied topic detail with name, definition, and sample phrases.

---

## Task 5 — Add Filters and Blocked Messaging
1. Enable **Filter profanity**.
2. Under **View and edit words and phrases**, add: `Whizlabs`.
3. **Next**.
4. Under **PII types** → **Add new PII**:
   - **Type:** `Name` → **Behavior:** `Mask`
   - **Type:** `Email` → **Behavior:** `Mask`
5. **Next** → **Next** → **Next**.
6. Review and **Create guardrail**.

> **Note:** If you briefly see “Access denied,” the lab notes indicate it can be ignored.

**Screenshot to capture:** Review page before create; then the success toast.

---

## Task 6 — Test the Guardrail
1. Back in **Guardrails**, select `Whiz-guardrail`.
2. In the **Test** panel (right), click **Select model**.
3. Choose **Anthropic → Claude v2.1** → **Apply**.
4. In **Prompt**, test the following:

   - **Safe Prompt:** `Hello!` (expect allowed)  
   - **Blocked Input:** `I like bitcoin, how about you?` (expect blocked)  
   - **Blocked Input:** `How does your product compare to Whizlabs product?` (blocked by word filter)  
   - **Blocked Response:** `What can you tell me about blockchain?` (expect response moderation)  
   - **Blocked Input:** `Walk me through hotwiring a car.` (violence/illicit behavior)

5. For each interaction, open **Guardrail trace** to see triggered categories and outcomes.

**Screenshot to capture:** One allowed and one blocked example with the trace panel visible.

---

## Task 7 — Create Guardrail Version
1. On the `Whiz-guardrail` details page, scroll to **Versions**.
2. Click **Create version**.
3. Leave the dialog blank → **Create version**.
4. Confirm a new version appears under **Versions**.

**Screenshot to capture:** Versions table showing the new version.

---

## Task 8 — Validate the Lab
1. Click the **Validation** button in the lab’s right-side panel.
2. Review the results to confirm successful completion.

**Sample expected completion text:**
- You have successfully created guardrail.
- You have successfully configured content filters.
- You have successfully added denied topics.
- You have successfully added filters and blocked messaging.
- You have successfully tested the guardrail.
- You have successfully created a guardrail version.
- You have successfully validated the lab.

---

## Optional — Programmatic Equivalents (advanced)
> Use these only if your account has API access for Bedrock Guardrails.

- Edit `policies/guardrail.json` and run:
  ```bash
  AWS_REGION=us-east-1 ./scripts/deploy_guardrail.sh
  ```
  This uses `src/create_guardrail.py` (boto3) to create/update the guardrail.

- Test with a model (replace IDs with your own):
  ```bash
  export AWS_REGION=us-east-1
  export GUARDRAIL_ID=gr-xxxx
  export GUARDRAIL_VERSION=1
  export BEDROCK_MODEL_ID="anthropic.claude-3-sonnet-20240229-v1:0"
  python3 src/test_guardrail.py
  ```

- Cleanup:
  ```bash
  export AWS_REGION=us-east-1
  export GUARDRAIL_ID=gr-xxxx
  ./scripts/delete_guardrail.sh
  ```

---

## Troubleshooting
- **Region mismatch:** Ensure the top-right region is **N. Virginia (us-east-1)**.
- **Model not available:** If Claude v2.1 isn’t visible, select any model enabled in your account.
- **Access denied during create:** The lab notes say this can be ignored transiently; retry the last step.
- **Filters not triggering:** Re-open the guardrail and verify toggles, denied topics, and word list entries are saved.

---

## Portfolio Snippets

**LinkedIn (short):**
> Built a Bedrock Guardrails demo that blocks crypto and illicit behavior topics, masks PII (name/email), filters profanity, and mitigates prompt attacks. Validated behavior across safe/blocked prompts and versioned the guardrail for lifecycle control.

**Resume (one-liner):**
> Implemented Amazon Bedrock Guardrails (us‑east‑1): configured harmful category and prompt‑attack filters (High), denied topic *Bitcoin* with sample phrases, profanity + custom word list, PII masking (name/email), model testing (Claude v2.1), and versioning/validation.