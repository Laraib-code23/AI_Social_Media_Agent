# Ai Social Media Agent — Barakah Bakes (@Ausp5825)

An automated, human-in-the-loop social media content workflow built in **n8n** for **Barakah Bakes** (`@Ausp5825`), a homemade bakery in **Hyderabad, Sindh** offering custom cakes, loaf cakes, pizza, burgers, patties, and khasta tikiya made to order.

- **Assigned By:** Sir Talha Khan
- **Collaborator:** Tanzeel Ahmad

## What This Project Does

- **Brand Brief & Guardrails:** Keeps `Barakah Bakes`, `@Ausp5825`, and `Hyderabad` fixed with a warm homemade tone, banned words (`cheap`, `stale`, `artificial`, `chemical`, `preservatives`, `mass-produced`, `factory-made`), and a clear Call to Action asking readers to DM `@Ausp5825` on Instagram to order.
- **Multi-Platform Drafts & Visuals:** Generates platform-tailored drafts for **LinkedIn**, **X**, and **Instagram** (`Generate Social Drafts` with Gemini + Structured Output), checks X post length (`If` + `Trim X code` for `<= 280` characters), generates a food photography prompt and image (`IMage Prompt generator` + `Generate Image`), and sends a review email via **Gmail**.
- **Human Approval, Revision Loop & Calendar:** Pauses for human review (`Human Approval` + `Approved?`). Approved items are formatted (`Code in JavaScript`) and appended to **`Sheet1`** of **Barakah Bakes Content Calendar** (`post_at`, `platform`, `text`, `image`, `status`), while rejected items loop through `Prepare Revision` back into draft generation with reviewer feedback.
- **Detailed Node Flow:** See [WORKFLOW.md](WORKFLOW.md) for the full node-by-node architecture and queue design (`Ideas_Queue`).

## Cost & Evaluation Summary

- **Estimated Live LLM Cost:** `~$0.0023–$0.0084` USD per full run (`~$0.023–$0.084` USD across 10 runs), depending on model tier and token usage.
- **Evaluation:** Evaluated 10 seasonal ideas × 3 platforms (`30` drafts total) using a standalone `Code` check (`$0` extra AI cost): **30/30 passed**.

## Setup & Demo Video

1. Import `workflow.json` into **n8n** and attach your **Google Gemini**, **OpenAI**, **Gmail**, and **Google Sheets** credentials.
2. Confirm **Barakah Bakes Content Calendar** (`Sheet1`) has columns `post_at`, `platform`, `text`, `image`, and `status`.
3. **2-Minute Demo Video:** *[Add your 2-minute Google Drive or YouTube Unlisted link here]*
