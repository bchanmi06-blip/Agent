# scripts/research-references.py
# Module for researching and fetching HALO brand reference site candidates.

import json
import os

def load_baselines():
    with open("data/existing-references.json", "r", encoding="utf-8") as f:
        existing = json.load(f)["brands"]
    with open("data/excluded-references.json", "r", encoding="utf-8") as f:
        excluded = json.load(f)["brands"]
    return set(existing + excluded)

if __name__ == "__main__":
    baseline_set = load_baselines()
    print(f"[Research Module] Baseline set loaded. Total excluded/existing: {len(baseline_set)}")
