import os

def rename_and_clean_workspace(root_dir="C:\\Users\\SBS\\pcm"):
    output_dir = os.path.join(root_dir, "output")
    
    # 1. output/ 디렉터리 내 파일 정리 및 한글 파일명 변경
    if os.path.exists(output_dir):
        files_to_remove = ["01-자료목록.md", "02-분류결과.md", "03-분석보고서.md"]
        for f in files_to_remove:
            path = os.path.join(output_dir, f)
            if os.path.exists(path):
                try:
                    os.remove(path)
                except Exception as e:
                    print(f"Error removing {f}: {e}")
                    
        renames_output = {
            "halo_classified_references_batch1.txt": "HALO_분류레퍼런스_1차배치.txt",
            "halo_classified_references_final.txt": "HALO_분류레퍼런스_최종완성본.txt"
        }
        for old_name, new_name in renames_output.items():
            old_p = os.path.join(output_dir, old_name)
            new_p = os.path.join(output_dir, new_name)
            if os.path.exists(old_p):
                try:
                    os.rename(old_p, new_p)
                except Exception as e:
                    print(f"Error renaming {old_name}: {e}")

    # 2. 루트 워크스페이스 내 파일 한글 파일명 변경
    renames_root = {
        "homepage_reference_skill_draft.txt": "홈페이지_레퍼런스_스킬초안.txt",
        "HALO_Reference_Classification_Result.txt": "HALO_레퍼런스_분류결과.txt",
        "HALO_Reference_Research_Batch1.txt": "HALO_레퍼런스_리서치_1차배치.txt",
        "halo_classified_references_200.txt": "HALO_분류레퍼런스_200개.txt",
        "halo_classified_references_batch1.txt": "HALO_분류레퍼런스_1차배치.txt",
        "halo_classified_references_batch1_result.txt": "HALO_분류레퍼런스_1차결과.txt",
        "halo_classified_references_final.txt": "HALO_분류레퍼런스_최종.txt",
        "halo_classified_references_user_anchors.txt": "HALO_분류레퍼런스_앵커.txt",
        "halo_reference_candidates_batch1.json": "HALO_레퍼런스후보_1차배치.json",
        "halo_reference_candidates_final.json": "HALO_레퍼런스후보_최종.json",
        "halo_reference_drops_batch1.txt": "HALO_레퍼런스제외_1차배치.txt",
        "halo_reference_drops_final.txt": "HALO_레퍼런스제외_최종.txt",
        "site_inspection.json": "사이트_실측검사.json",
        "build_full_scale_200.py": "전체200개수집기.py",
        "create_batch1_files.py": "1차배치파일생성기.py",
        "create_phase7_structure.py": "단계7구조생성기.py",
        "create_scripts_module.py": "스크립트모듈생성기.py",
        "fetch_references.py": "레퍼런스수집기.py",
        "generate_final_200_txt.py": "최종200개생성기.py",
        "generate_txt_file.py": "텍스트파일생성기.py"
    }

    for old_name, new_name in renames_root.items():
        old_p = os.path.join(root_dir, old_name)
        new_p = os.path.join(root_dir, new_name)
        if os.path.exists(old_p):
            try:
                os.rename(old_p, new_p)
                print(f"Renamed {old_name} -> {new_name}")
            except Exception as e:
                print(f"Error renaming {old_name}: {e}")

    # 3. scripts/ 디렉터리 내 스크립트 한글 파일명 변경
    scripts_dir = os.path.join(root_dir, "scripts")
    if os.path.exists(scripts_dir):
        renames_scripts = {
            "check_results.py": "결과검사기.py",
            "generate_8step_reports.py": "8단계보고서생성기.py",
            "generate_custom_structure_txt.py": "맞춤구조생성기.py",
            "generate_reports.py": "보고서일괄생성기.py",
            "generate_split_utf8_reports.py": "분할보고서생성기.py",
            "generate_txt_reports.py": "텍스트보고서생성기.py",
            "generate_unverified_and_verified_reports.py": "검증전후파일생성기.py",
            "update_comparison_with_counts.py": "비교분석갱신기.py"
        }
        for old_name, new_name in renames_scripts.items():
            old_p = os.path.join(scripts_dir, old_name)
            new_p = os.path.join(scripts_dir, new_name)
            if os.path.exists(old_p):
                try:
                    os.rename(old_p, new_p)
                    print(f"Renamed script {old_name} -> {new_name}")
                except Exception as e:
                    print(f"Error renaming script {old_name}: {e}")

if __name__ == "__main__":
    rename_and_clean_workspace()
