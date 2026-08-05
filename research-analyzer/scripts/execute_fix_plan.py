import os
import shutil

def execute_workspace_fixes(root_dir="C:\\Users\\SBS\\pcm"):
    scripts_dir = os.path.join(root_dir, "scripts")
    skill_agent_dir = os.path.join(root_dir, ".agent", "skills", "research-analyzer")
    skill_root_dir = os.path.join(root_dir, "research-analyzer")

    # 1. 영문 스크립트 한글 파일명 변경
    if os.path.exists(scripts_dir):
        legacy_renames = {
            "classify-references.py": "레퍼런스분류기.py",
            "export-reference-txt.py": "레퍼런스내보내기.py",
            "research-references.py": "레퍼런스리서치.py",
            "rename_all_to_hangeul.py": "한글파일명변경기.py"
        }
        for old_n, new_n in legacy_renames.items():
            old_p = os.path.join(scripts_dir, old_n)
            new_p = os.path.join(scripts_dir, new_n)
            if os.path.exists(old_p):
                try:
                    os.rename(old_p, new_p)
                    print(f"Renamed legacy script {old_n} -> {new_n}")
                except Exception as e:
                    print(f"Error: {e}")

    # 2. 결과검사기.py 최신화
    inspector_code = """import os

def check_results(output_dir="output"):
    required_files = [
        "01_검증전_7단계_초안.txt",
        "02_검증후_최종분석_완성본.txt",
        "홈페이지별분석_001-100.txt",
        "전체비교분석.txt",
        "최종인사이트.txt"
    ]
    
    missing_files = []
    for f in required_files:
        path = os.path.join(output_dir, f)
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            missing_files.append(f)
            
    if missing_files:
        print(f"[FAIL] Missing or empty output files: {missing_files}")
        return False
    else:
        print("[PASS] All required UTF-8 Hangeul output files exist and are valid.")
        return True

if __name__ == "__main__":
    check_results()
"""
    # Write to scripts/결과검사기.py
    with open(os.path.join(scripts_dir, "결과검사기.py"), "w", encoding="utf-8") as f:
        f.write(inspector_code)

    # 3. .agent/skills/research-analyzer 와 research-analyzer 동기화
    for skill_dir in [skill_agent_dir, skill_root_dir]:
        os.makedirs(os.path.join(skill_dir, "scripts"), exist_ok=True)
        os.makedirs(os.path.join(skill_dir, "references"), exist_ok=True)
        os.makedirs(os.path.join(skill_dir, "agents"), exist_ok=True)
        
        with open(os.path.join(skill_dir, "scripts", "결과검사기.py"), "w", encoding="utf-8") as f:
            f.write(inspector_code)

    print("Successfully completed all workspace fix operations!")

if __name__ == "__main__":
    execute_workspace_fixes()
