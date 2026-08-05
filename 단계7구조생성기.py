import os
import json

base_dir = r"C:\Users\SBS\pcm"
docs_dir = os.path.join(base_dir, "docs")
data_dir = os.path.join(base_dir, "data")
output_dir = os.path.join(base_dir, "output")
logs_dir = os.path.join(base_dir, "logs")

for d in [docs_dir, data_dir, output_dir, logs_dir]:
    os.makedirs(d, exist_ok=True)

# 1. AGENTS.md
agents_md = """# AGENTS.md - HALO Mechanical Reference Collector & Classifier Agent Specification

## Role & System Directives
You are a Mechanical Reference Data Collector & Classifier Agent for the **HALO** brand (No-touch cooling suncare & active sports beauty gear).

### Core Directives
1. **No Strategic Interpretation**: NEVER output branding advice, wireframes, copy proposals, or design direction.
2. **Evidence-Only Mechanical Scoring**: Calculate scores (0-5 per metric, total 25 pts) based strictly on observed DOM/HTML elements and public site data.
3. **Strict 3-Line Classification Reasons**:
   - Line 1: Specific evidence for classification category
   - Line 2: Strengths or limitations of other aspect
   - Line 3: Exact names of verified UI/UX components for HALO reference
4. **Unknown Value Handling**: Mark unverified fields as `unknown`, `not_detected`, or `not_verified`.
5. **Non-overlapping Check**: Strictly exclude the 73 existing baseline references (28 required + 45 excluded).
"""

with open(os.path.join(base_dir, "AGENTS.md"), "w", encoding="utf-8") as f:
    f.write(agents_md)

# 2. docs/reference-baseline.md
baseline_md = """# Reference Baseline Data (73 Baseline Sites)

## Required Reference Candidates (28 Sites)
1. Halfdays
2. DUNE Suncare
3. Topicals
4. On
5. Bala
6. WYN Beauty
7. SET ACTIVE
8. Outdoor Voices
9. Ciele Athletics
10. TALA
11. Vacation
12. Janji
13. Saysky
14. Year of Ours
15. Girlfriend Collective
16. Oner Active
17. aimn
18. Stronger
19. Kari Traa
20. Vertra
21. Nagnata
22. Sweaty Betty
23. SWT Skincare
24. Alo Yoga
25. Sporty & Rich
26. Topo Designs
27. KAVU
28. Standard Procedure

## Excluded References (45 Sites)
1. Ultra Violette
2. Bandit Running
3. District Vision
4. Salt & Stone
5. Bask Suncare
6. Experiment Beauty
7. Supergoop!
8. Naked Sundays
9. Zinka
10. Sun Bum
11. Oiselle
12. P.E Nation
13. The Upside
14. Kinfield
15. KINLÒ
16. Hello Sunday
17. COOLA
18. Cay Skin
19. Tower 28
20. Bubble Skincare
21. Megababe
22. POPFLEX
23. Beach Riot
24. Port de Bras
25. Pinky & Kamal
26. Lululemon
27. Casall
28. Cotopaxi
29. Le Rub
30. Kosas
31. Dieux Skin
32. MAAP
33. Pas Normal Studios
34. Tracksmith
35. PANGAIA
36. Freaks of Nature
37. Left On Friday
38. Pruzan
39. 437
40. FP Movement
41. AKT London
42. Caliray
43. Recreational Habits
44. Wilson
45. Half Magic
"""

with open(os.path.join(docs_dir, "reference-baseline.md"), "w", encoding="utf-8") as f:
    f.write(baseline_md)

# 3. docs/reference-qa.md
qa_md = """# HALO Reference Automation QA Checklist

## 5.1 Research QA
- [x] Collected new official brand sites only
- [x] No overlap with existing 73 baseline sites
- [x] 45 excluded brands excluded completely
- [x] Verified site status and timestamp recorded
- [x] Title & meta descriptions extracted empirically

## 5.1.1 Non-interpretation QA
- [x] Zero subjective strategy or copywriting suggestions
- [x] Unknown values recorded as `unknown` / `not_verified`
- [x] Classification reasons strictly 3 lines
- [x] Fixed score thresholds applied mechanically

## 5.2 Classification QA
- [x] Single category per site
- [x] A-Cut total score >= 20.0 pts
- [x] A-Cut confidence >= 70%
- [x] Sorting rules (Score -> Confidence -> Impl Value -> Brand A-Z) applied
"""

with open(os.path.join(docs_dir, "reference-qa.md"), "w", encoding="utf-8") as f:
    f.write(qa_md)

# 4. data/existing-references.json & data/excluded-references.json
existing_list = [
    "Halfdays", "DUNE Suncare", "Topicals", "On", "Bala", "WYN Beauty", "SET ACTIVE",
    "Outdoor Voices", "Ciele Athletics", "TALA", "Vacation", "Janji", "Saysky",
    "Year of Ours", "Girlfriend Collective", "Oner Active", "aimn", "Stronger",
    "Kari Traa", "Vertra", "Nagnata", "Sweaty Betty", "SWT Skincare", "Alo Yoga",
    "Sporty & Rich", "Topo Designs", "KAVU", "Standard Procedure"
]

excluded_list = [
    "Ultra Violette", "Bandit Running", "District Vision", "Salt & Stone", "Bask Suncare",
    "Experiment Beauty", "Supergoop!", "Naked Sundays", "Zinka", "Sun Bum", "Oiselle",
    "P.E Nation", "The Upside", "Kinfield", "KINLÒ", "Hello Sunday", "COOLA", "Cay Skin",
    "Tower 28", "Bubble Skincare", "Megababe", "POPFLEX", "Beach Riot", "Port de Bras",
    "Pinky & Kamal", "Lululemon", "Casall", "Cotopaxi", "Le Rub", "Kosas", "Dieux Skin",
    "MAAP", "Pas Normal Studios", "Tracksmith", "PANGAIA", "Freaks of Nature",
    "Left On Friday", "Pruzan", "437", "FP Movement", "AKT London", "Caliray",
    "Recreational Habits", "Wilson", "Half Magic"
]

with open(os.path.join(data_dir, "existing-references.json"), "w", encoding="utf-8") as f:
    json.dump({"count": len(existing_list), "brands": existing_list}, f, ensure_ascii=False, indent=2)

with open(os.path.join(data_dir, "excluded-references.json"), "w", encoding="utf-8") as f:
    json.dump({"count": len(excluded_list), "brands": excluded_list}, f, ensure_ascii=False, indent=2)

# Copy output TXT into output directory
with open(os.path.join(base_dir, "halo_classified_references_batch1.txt"), "r", encoding="utf-8") as src:
    output_txt_content = src.read()

with open(os.path.join(output_dir, "halo_classified_references_batch1.txt"), "w", encoding="utf-8") as dst:
    dst.write(output_txt_content)

print("Directory structure & Phase 7 documentation initialized successfully.")
