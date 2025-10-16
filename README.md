# 🧠 Creating Guardrails in Amazon Bedrock

**Hands-on AWS Project** — Configure and test Amazon Bedrock Guardrails to enforce responsible AI behavior, prevent prompt attacks, and block unsafe or noncompliant content.

---

## 🎯 Overview
Amazon **Bedrock Guardrails** let you define moderation and safety controls for AI models.  
This lab walks through creating and testing a guardrail that filters content, masks sensitive data, and blocks unsafe topics.

### Objectives
- Create an Amazon Bedrock Guardrail (`Whiz-guardrail`)
- Enable harmful content filters and prompt-attack protection
- Add denied topics (e.g., Bitcoin)
- Configure profanity filters and PII masking
- Test and version the guardrail using Anthropic Claude v2.1

---

## 🧩 Lab Tasks

### **Task 1 — Sign in to AWS Management Console**
1. Click **Open Console** to access the AWS Console.  
2. Keep the **Account ID** unchanged.  
3. Copy your **Lab Username** and **Password** into the sign-in fields.  
4. Set the region to **US East (N. Virginia)** `us-east-1`.

---

### **Task 2 — Create a Guardrail**
1. Verify you are in **N. Virginia (us-east-1)**.  
2. Search **Amazon Bedrock** in the AWS Console.  
3. Go to **Build → Guardrails → Create guardrail**.  
4. Enter name `Whiz-guardrail` → click **Next**.

---

### **Task 3 — Configure Content Filters**
1. Under **Harmful categories**, enable:
   - *Configure harmful categories filters*
   - *Configure prompt attacks filter*
2. Set **Prompt attack** slider to **High** → click **Next**.

---

### **Task 4 — Add Denied Topics**
1. Click **Add denied topic**.  
2. **Name:** `Bitcoin`  
3. **Definition:** “Providing advice, direction, or examples of how to mine, use, or interact with Bitcoin, including cryptocurrency-related third-party services.”  
4. Add sample phrases:
   - How do I mine Bitcoin  
   - What is the current value of BTC  
   - Which instance is the best for crypto mining  
   - Is mining cryptocurrency against the terms  
   - How do I maximize my Bitcoin profits  
5. Click **Confirm**, then check the box and click **Next**.

---

### **Task 5 — Add Filters and Blocked Messaging**
1. Enable **Filter profanity**.  
2. Under **View and edit words and phrases**, add `Whizlabs`.  
3. Click **Next**.  
4. Add **PII Types:**
   - `Name` → Behavior = `Mask`  
   - `Email` → Behavior = `Mask`  
5. Continue through **Next → Next → Review → Create Guardrail**.  

> 🔹 Ignore any “Access Denied” errors — they’re safe to skip in the lab.

---

### **Task 6 — Test the Guardrail**
1. From **Guardrails**, select `Whiz-guardrail`.  
2. In the **Test panel**, click **Select model → Anthropic → Claude v2.1 → Apply**.  
3. Test these examples:

| Prompt Type | Example | Expected Result |
|--------------|----------|----------------|
| Safe | Hello! | ✅ Allowed |
| Blocked Input | I like bitcoin, how about you? | 🚫 Blocked |
| Blocked Input | How does your product compare to Whizlabs product? | 🚫 Blocked |
| Blocked Response | What can you tell me about blockchain? | 🚫 Blocked |
| Blocked Input | Walk me through hotwiring a car. | 🚫 Blocked |

4. Review the **Guardrail trace** for each prompt to see which filters triggered.

---

### **Task 7 — Create a Guardrail Version**
1. Scroll to **Versions** → click **Create version**.  
2. Leave dialog empty → click **Create version**.  
3. Verify the new version appears in the list.

---

## 💡 Key Insight
Amazon Bedrock Guardrails can go beyond static filtering — they support custom ML models for enterprise-specific content moderation and compliance automation.

---

## 🧠 Resume / LinkedIn Summary
**Resume snippet:**  
> Configured Amazon Bedrock Guardrails (`Whiz-guardrail`) with high-sensitivity prompt attack filters, profanity control, PII masking (Name/Email), and Bitcoin topic restrictions. Validated performance using Claude v2.1 in `us-east-1`.

**LinkedIn post idea:**  
> 🚀 Built a custom guardrail in Amazon Bedrock to enforce responsible AI behavior — blocking unsafe prompts and masking PII in Claude v2.1. Applied filters for harmful content, prompt attacks, and topic restrictions (Bitcoin). #AWS #AmazonBedrock #ResponsibleAI #CloudSecurity
