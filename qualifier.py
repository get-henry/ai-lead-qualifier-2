#!/usr/bin/env python3
"""
AI Lead Qualifier Agent
Takes a CSV of LinkedIn prospects, scores each by ICP fit, outputs a prioritized sheet.
"""

import anthropic
import csv
import json
import sys
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path


ICP_CRITERIA = """
Ideal Customer Profile (ICP) for an AI Automation Consultant:
- Title: VP/Director/Head of Sales, RevOps, Marketing Ops, or Revenue
- Company size: 50–2000 employees (mid-market)
- Industry: SaaS, Tech, Professional Services, or Financial Services
- Signal: Company is growing (hiring, funding, expansion news)
- Pain: Manual reporting, slow lead qualification, or large SDR/BDR team
"""

SCORE_PROMPT = """You are a B2B sales qualification expert. Score this prospect's ICP fit.

{icp}

Prospect:
- Name: {name}
- Title: {title}
- Company: {company}
- Industry: {industry}
- Company Size: {size}
- Notes: {notes}

Return ONLY valid JSON with these fields:
{{
  "score": <integer 1-10>,
  "tier": "<Hot|Warm|Cold>",
  "reasons": ["<reason1>", "<reason2>", "<reason3>"],
  "suggested_hook": "<one sentence opening line for outreach>"
}}
"""


def score_prospect(client: anthropic.Anthropic, prospect: dict) -> dict:
    prompt = SCORE_PROMPT.format(
        icp=ICP_CRITERIA,
        name=prospect.get("name", ""),
        title=prospect.get("title", ""),
        company=prospect.get("company", ""),
        industry=prospect.get("industry", ""),
        size=prospect.get("company_size", ""),
        notes=prospect.get("notes", ""),
    )

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system="You are a B2B sales qualification expert. Always respond with valid JSON only.",
        messages=[{"role": "user", "content": prompt}],
    )

    try:
        return json.loads(message.content[0].text)
    except json.JSONDecodeError:
        return {"score": 0, "tier": "Unknown", "reasons": [], "suggested_hook": ""}


def qualify_leads(input_csv: str, output_csv: str) -> None:
    client = anthropic.Anthropic()

    with open(input_csv, newline="") as f:
        prospects = list(csv.DictReader(f))

    print(f"Qualifying {len(prospects)} prospects...")

    results = []
    for i, prospect in enumerate(prospects, 1):
        print(f"  [{i}/{len(prospects)}] {prospect.get('name')} @ {prospect.get('company')}...")
        scored = score_prospect(client, prospect)
        results.append({**prospect, **scored})

    results.sort(key=lambda x: x.get("score", 0), reverse=True)

    fieldnames = list(prospects[0].keys()) + ["score", "tier", "reasons", "suggested_hook"]
    with open(output_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in results:
            row["reasons"] = " | ".join(row.get("reasons", []))
            writer.writerow(row)

    print(f"\nDone. Prioritized leads saved to: {output_csv}")
    print("\nTop 3 leads:")
    for r in results[:3]:
        print(f"  [{r.get('score')}/10 {r.get('tier')}] {r.get('name')} @ {r.get('company')}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python qualifier.py <input.csv> <output.csv>")
        print("Example: python qualifier.py prospects.csv qualified_leads.csv")
        sys.exit(1)

    qualify_leads(sys.argv[1], sys.argv[2])
