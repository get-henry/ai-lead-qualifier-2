# AI Lead Qualifier Agent

> Drop in a list of LinkedIn prospects. Get back a scored, prioritized sheet — with a personalized outreach hook for each hot lead.

Built for Sales and RevOps leaders who are tired of manually triaging hundreds of prospects.

---

## What It Does

1. Reads a CSV of prospects (name, title, company, industry, size)
2. Scores each one 1–10 against a configurable ICP
3. Labels them **Hot / Warm / Cold**
4. Generates a personalized outreach opening line for each
5. Outputs a sorted CSV — best leads at the top

---

## Demo

![AI Lead Qualifier Demo](demo.png)

```
$ python qualifier.py sample_prospects.csv output.csv

Qualifying 8 prospects...
  [1/8] Sarah Chen @ Lattice...
  [2/8] Marcus Webb @ Rippling...
  [3/8] Priya Nair @ Brex...
  ...

Done. Prioritized leads saved to: output.csv

Top 3 leads:
  [9/10 Hot] Priya Nair @ Brex
  [8/10 Hot] Sarah Chen @ Lattice
  [8/10 Hot] Marcus Webb @ Rippling
```

**Output CSV columns:**
| name | title | company | score | tier | reasons | suggested_hook |
|------|-------|---------|-------|------|---------|----------------|
| Priya Nair | Head of Marketing Ops | Brex | 9 | Hot | Growing fintech, hiring RevOps... | "Saw you're scaling the RevOps team — curious how you're handling lead routing as volume picks up..." |

---

## Setup

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
```

---

## Usage

```bash
python qualifier.py prospects.csv qualified_leads.csv
```

**Input CSV columns** (add any extras, they pass through):
```
name, title, company, industry, company_size, linkedin_url, notes
```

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

SDRs spend 30–40% of their time on manual prospect research and triage. This agent compresses that to seconds per lead — and outputs copy-paste outreach openers to boot.

*Built by [Henry Tran](https://linkedin.com/in/get-henry) — AI automation for Revenue teams.*
