# AI Lead Qualifier Agent

> AI agent that evaluates your enriched prospect list and scores each lead by ICP fit — so your SDRs know who to call first.

Built for Sales and RevOps leaders who are tired of manually triaging hundreds of prospects.

---

## How It Works

1. You provide a CSV of prospects with key fields (title, company, industry, size, notes)
2. The agent evaluates each lead against your ICP using Claude AI
3. Each prospect gets a score (1–10), a tier (Hot / Warm / Cold), reasoning, and a personalized outreach hook
4. Outputs a sorted CSV — highest-fit leads at the top

> **Note:** The agent scores based on the data you provide — including any notes, signals, or research you've already enriched. The richer your input data, the sharper the scoring. A `--enrich` flag for automated web research is planned for a future release.

---

## Demo

![AI Lead Qualifier Demo](demo.png)

```bash
$ python qualifier.py sample_prospects.csv qualified_leads.csv

Qualifying 8 prospects...
  [1/8] Priya Nair @ Vantara HQ...
  [2/8] Sarah Chen @ Crestline Systems...
  [3/8] Marcus Webb @ Orbify...
  ...

Done. Prioritized leads saved to: qualified_leads.csv

Top 3 leads:
  [9/10 🔥 Hot] Priya Nair @ Vantara HQ
  → "Saw you're scaling the RevOps team — curious how you're handling lead routing as volume picks up."

  [8/10 🔥 Hot] Sarah Chen @ Crestline Systems
  → "Noticed your post about CRM data quality — that's exactly the problem we solve for RevOps orgs at your scale."

  [8/10 🔥 Hot] Marcus Webb @ Orbify
  → "Congrats on the Series C — growth stage is usually when manual qualification starts breaking down. Worth a quick chat?"
```

**Output CSV columns:**
| name | title | company | score | tier | reasons | suggested_hook |
|------|-------|---------|-------|------|---------|----------------|
| Priya Nair | Head of Marketing Ops | Vantara HQ | 9 | Hot | Scaling RevOps, hiring signals... | "Saw you're scaling the RevOps team..." |

---

## Try the demo (no API key needed)

```bash
python demo.py
```

---

## Setup

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key:

```bash
cp .env.example .env
# then edit .env and set ANTHROPIC_API_KEY=sk-ant-...
```

---

## Usage

```bash
python qualifier.py prospects.csv qualified_leads.csv
```

**Input CSV columns** (add any extras — they pass through to the output):

| Column | Required | Notes |
|--------|----------|-------|
| `name` | ✓ | Full name |
| `title` | ✓ | Job title |
| `company` | ✓ | Company name |
| `industry` | ✓ | e.g. SaaS, Fintech |
| `company_size` | ✓ | Headcount or range |
| `notes` | Recommended | Recent news, signals, hiring activity — this improves scoring accuracy |
| `linkedin_url` | Optional | Passes through to output |

---

## Customize Your ICP

Edit the `ICP_CRITERIA` block in `qualifier.py`:

```python
ICP_CRITERIA = """
Ideal Customer Profile:
- Title: VP/Director of Sales, RevOps, Marketing Ops
- Company size: 50–2000 employees
- Industry: SaaS, Tech, Professional Services
...
"""
```

---

## Stack

- Python 3.10+
- [Anthropic Claude API](https://docs.anthropic.com) (`claude-sonnet-4-6`)

---

## Why This Matters

SDRs spend 30–40% of their time on manual prospect triage. This agent compresses that to seconds per lead — and outputs copy-paste outreach openers to boot.

---

Built by [Henry Tran](https://linkedin.com/in/gethenry) | [RevOps Marketing](https://revopsmarketing.net)
Part of an open-source suite of AI agents for revenue teams.
