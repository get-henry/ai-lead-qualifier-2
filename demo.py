#!/usr/bin/env python3
"""Demo output for AI Lead Qualifier Agent — matches real qualifier.py output format."""
import time

prospects = [
    ("Priya Nair", "Vantara HQ"),
    ("Sarah Chen", "Crestline Systems"),
    ("Marcus Webb", "Orbify"),
    ("Diana Rossi", "Velox Analytics"),
    ("Carlos Mendez", "Synapse Labs"),
    ("Alex Kim", "Novara Inc"),
    ("Tom Bradley", "Maplewood Goods"),
    ("Jennifer Walsh", "Meridian Corp"),
]

print(f"Qualifying {len(prospects)} prospects...")
for i, (name, company) in enumerate(prospects, 1):
    print(f"  [{i}/{len(prospects)}] {name} @ {company}...")
    time.sleep(0.3)

print(f"\nDone. Prioritized leads saved to: qualified_leads.csv")
print("\nTop 3 leads:")
print("  [9/10 Hot] Priya Nair @ Vantara HQ")
print("  [8/10 Hot] Sarah Chen @ Crestline Systems")
print("  [8/10 Hot] Marcus Webb @ Orbify")
