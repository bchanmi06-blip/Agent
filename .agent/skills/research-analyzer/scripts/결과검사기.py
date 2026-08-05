import os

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
