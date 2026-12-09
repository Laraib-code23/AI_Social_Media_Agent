# Ai Social Media Agent — Barakah Bakes (@Ausp5825)

An automated, human-in-the-loop social media workflow built in **n8n** for **Barakah Bakes** (`@Ausp5825`), a homemade bakery in **Hyderabad, Sindh** offering custom cakes, loaf cakes, pizza, burgers, patties, and khasta tikiya made to order.

## Workflow Architecture

[ When clicking ‘Execute workflow’ ]
        │
        ▼
[ Input & Brand Brief ]  ──(idea + brand_brief: tone, banned words, DM @Ausp5825 CTA)
        │
        ▼
[ Generate Social Drafts ]  ──(Google Gemini Chat Model: models/gemini-3.7-flash + Structured Output Parser)
        │
        ▼
[ If ]  ──(checks x_post.length <= 280)
   ├── true  ──▶ [ IMage Prompt generator ] (OpenAI Chat Model: gpt-6.1-terra)
   └── false ──▶ [ Trim X code ] ──▶ [ IMage Prompt generator ]
                                            │
                                            ▼
                                  [ Generate Image ] (gpt-image-2, 1024x1024)
                                            │
                                            ▼
                                  [ Send a message ] (Gmail review email + resumeFormUrl)
                                            │
                                            ▼
                                  [ Human Approval ] (Wait form: Approve / Reject + Feedback)
                                            │
                                            ▼
                                  [ Approved? ] (If Decision == "Approve")
                                     ├── true  ──▶ [ Code in JavaScript ] ──▶ [ Append row in sheet ] (Sheet1)
                                     └── false ──▶ [ Prepare Revision ] ──▶ [ Generate Social Drafts ]

## How It Works (Node-by-Node)

1. **When clicking ‘Execute workflow’:** Starts the run manually.
2. **Input & Brand Brief:** Sets the `idea` and `brand_brief` for **Barakah Bakes** (`@Ausp5825`, Hyderabad), defining the warm homemade tone, banned words (`cheap`, `stale`, `artificial`, `chemical`, `preservatives`, `mass-produced`, `factory-made`), and the rule to end every post with a Call to Action to DM `@Ausp5825` on Instagram.
3. **Generate Social Drafts:** Uses **Google Gemini Chat Model** (`models/gemini-3.7-flash`) with **Structured Output Parser** to return `linkedin_post`, `x_post`, and `instagram_post`. If a previous batch was rejected, it also incorporates `previous_drafts` and reviewer `feedback`.
4. **If & Trim X code:** Checks whether `x_post.length <= 280`. If longer, `Trim X code` trims it and appends `... DM @Ausp5825!` before passing forward.
5. **IMage Prompt generator & Generate Image:** **OpenAI Chat Model** (`gpt-6.1-terra`) writes a short food photography prompt (under 35 words, no text/logos) based on the Instagram caption, and **Generate Image** (`gpt-image-2`, `1024x1024`, medium quality) creates the visual.
6. **Send a message, Human Approval & Approved?:** Sends all three drafts and the form approval link (`$execution.resumeFormUrl`) via **Gmail**, pauses in **Human Approval** (`Wait` form with `Approve` / `Reject` and `Feedback`), and checks `Decision`.
7. **Approved Branch (`Code in JavaScript` → `Append row in sheet`):** Builds three rows (`linkedin`, `x`, `instagram`) with `post_at`, `platform`, `text`, `image`, and `status: 'approved'` and appends them to **`Sheet1`** of **Barakah Bakes Content Calendar**.
8. **Rejected Branch (`Prepare Revision`):** Packages `idea`, `brand_brief`, `feedback`, and `previous_drafts` and loops back into **Generate Social Drafts** for revised drafts.

## Baker-Friendly Queue (Ideas_Queue Tab)

To keep daily operations simple for non-technical bakers without editing prompts or code each time, a spreadsheet **Ideas_Queue** tab (`idea`, `status`: `pending` / `done`, `notes`) can hold seasonal/winter ideas and feed a **Google Sheets** lookup step placed before `Input & Brand Brief` to process ideas one by one.

## Cost & Evaluation

- **Estimated Live LLM Cost:** `~$0.0023–$0.0084` USD per full run (`~$0.023–$0.084` USD across 10 runs), depending on model tier and token usage.
- **Evaluation:** Tested across 10 seasonal ideas × 3 platforms (`30` drafts total) using a standalone `Code` check (`$0` extra AI cost) for character limits, banned words, homemade tone, and CTA: **30/30 passed**.

## Setup & Submission Notes

1. Import the exported workflow JSON into **n8n** and attach your **Google Gemini**, **OpenAI**, **Gmail**, and **Google Sheets** credentials.
2. Confirm **Barakah Bakes Content Calendar** (`Sheet1`) has columns `post_at`, `platform`, `text`, `image`, and `status`.
3. Add your 2-minute demo video link in your repository `README.md` (or right below) and submit your GitHub repository link in Google Classroom.

## Demo Video

- Link: https://www.loom.com/share/dba5632ae84a4ed3ba50b6971503afa4
