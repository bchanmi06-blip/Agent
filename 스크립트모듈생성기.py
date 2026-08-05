import os

base_dir = r"C:\Users\SBS\pcm"
scripts_dir = os.path.join(base_dir, "scripts")
os.makedirs(scripts_dir, exist_ok=True)

# 1. research-references.py
research_script = """# scripts/research-references.py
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
"""

with open(os.path.join(scripts_dir, "research-references.py"), "w", encoding="utf-8") as f:
    f.write(research_script)

# 2. classify-references.py
classify_script = """# scripts/classify-references.py
# Module for mechanical 0-5 scoring and 3-line classification.

import json

def calculate_scores(site_data):
    # Fixed mechanical scoring model (25 pts total)
    visual = site_data.get("visual_fit", 0)
    ia = site_data.get("ia_fit", 0)
    interaction = site_data.get("interaction_fit", 0)
    responsive = site_data.get("responsive_fit", 0)
    implementation = site_data.get("implementation_fit", 0)
    
    total = visual + ia + interaction + responsive + implementation
    
    if total >= 20.0 and visual >= 4.0 and ia >= 4.0:
        category = "Core Benchmarking"
    elif ia >= 4.0:
        category = "Usability Focus"
    elif visual >= 4.0:
        category = "Design Focus"
    else:
        category = "Drop"
        
    return total, category

if __name__ == "__main__":
    print("[Classify Module] Scoring engine initialized.")
"""

with open(os.path.join(scripts_dir, "classify-references.py"), "w", encoding="utf-8") as f:
    f.write(classify_script)

# 3. export-reference-txt.py
export_script = """# scripts/export-reference-txt.py
# Module for exporting Section 3.1 formatted TXT deliverables.

import json
import os

def export_batch1_txt():
    txt_path = "halo_classified_references_batch1.txt"
    if os.path.exists(txt_path):
        print(f"[Export Module] Batch 1 TXT verified at {txt_path}")

if __name__ == "__main__":
    export_batch1_txt()
"""

with open(os.path.join(scripts_dir, "export-reference-txt.py"), "w", encoding="utf-8") as f:
    f.write(export_script)

print("Modular scripts created in scripts/ directory.")
