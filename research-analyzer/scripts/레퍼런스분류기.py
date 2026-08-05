# scripts/classify-references.py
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
