import os
import shutil

def sync_skill_folders(root_dir="C:\\Users\\SBS\\pcm"):
    src_scripts = os.path.join(root_dir, "scripts")
    skill_dirs = [
        os.path.join(root_dir, ".agent", "skills", "research-analyzer"),
        os.path.join(root_dir, "research-analyzer")
    ]

    for sk_dir in skill_dirs:
        dest_scripts = os.path.join(sk_dir, "scripts")
        os.makedirs(dest_scripts, exist_ok=True)
        
        # Copy scripts if src != dest
        if os.path.exists(src_scripts):
            for fname in os.listdir(src_scripts):
                s_path = os.path.join(src_scripts, fname)
                d_path = os.path.join(dest_scripts, fname)
                if os.path.isfile(s_path) and os.path.abspath(s_path) != os.path.abspath(d_path):
                    shutil.copy2(s_path, d_path)
                    
        # Verify references directory
        dest_ref = os.path.join(sk_dir, "references")
        os.makedirs(dest_ref, exist_ok=True)
        ref_src_class = os.path.join(root_dir, ".agent", "skills", "research-analyzer", "references", "classification.md")
        ref_dest_class = os.path.join(dest_ref, "classification.md")
        if os.path.exists(ref_src_class) and os.path.abspath(ref_src_class) != os.path.abspath(ref_dest_class):
            shutil.copy2(ref_src_class, ref_dest_class)

    print("Successfully synchronized all skill directories and scripts!")

if __name__ == "__main__":
    sync_skill_folders()
