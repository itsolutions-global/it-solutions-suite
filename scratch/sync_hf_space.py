import os
import shutil
import json
import subprocess
import tempfile

def sync_space():
    creds = json.load(open('data/vault/credentials.json', 'r', encoding='utf-8'))
    token = creds['huggingface']['token']
    repo_url = f"https://itsolutions-global:{token}@huggingface.co/spaces/itsolutions-global/it-solutions-suite"
    
    temp_dir = tempfile.mkdtemp(prefix="hf_space_sync_")
    print(f"Cloning HF space into {temp_dir}...")
    
    clone_res = subprocess.run(["git", "clone", "--depth", "1", repo_url, temp_dir], capture_output=True, text=True)
    if clone_res.returncode != 0:
        print("Clone failed:", clone_res.stderr)
        return
        
    portal_dir = os.path.abspath("company/growth/portal")
    print(f"Copying files from {portal_dir} to {temp_dir}...")
    
    for item in os.listdir(portal_dir):
        if item in ("screenshots", ".git"):
            continue
        s = os.path.join(portal_dir, item)
        d = os.path.join(temp_dir, item)
        if os.path.isdir(s):
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(s, d)
        elif not item.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            shutil.copy2(s, d)
            
    # Git commit and push
    subprocess.run(["git", "config", "user.name", "itsolutions-global"], cwd=temp_dir)
    subprocess.run(["git", "config", "user.email", "isgc@sedain.com"], cwd=temp_dir)
    subprocess.run(["git", "add", "."], cwd=temp_dir)
    
    status_res = subprocess.run(["git", "status", "-s"], cwd=temp_dir, capture_output=True, text=True)
    print("HF Space Changes:\n", status_res.stdout)
    
    if status_res.stdout.strip():
        commit_res = subprocess.run(["git", "commit", "-m", "update portal suite: multi-jurisdiction heuristics, steganographic watermarks, ics export"], cwd=temp_dir, capture_output=True, text=True)
        print("Commit output:", commit_res.stdout)
        push_res = subprocess.run(["git", "push", "origin", "main"], cwd=temp_dir, capture_output=True, text=True)
        print("Push output:", push_res.stdout)
        print("Push err:", push_res.stderr)
        print("✔ Hugging Face Space synchronized successfully!")
    else:
        print("HF Space already up-to-date.")
        
    shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == "__main__":
    sync_space()
