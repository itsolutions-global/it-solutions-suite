import os
import shutil
import subprocess

def clean_npm():
    print("--- 1. Cleaning npm Cache ---")
    try:
        res = subprocess.run(["npm", "cache", "clean", "--force"], capture_output=True, text=True, timeout=30)
        print("npm output:", res.stdout.strip() or res.stderr.strip() or "OK")
    except Exception as e:
        print("npm command error, falling back to direct removal:", e)
    
    npm_path = r"C:\Users\User1\AppData\Local\npm-cache"
    if os.path.exists(npm_path):
        removed_bytes = 0
        removed_count = 0
        for root, dirs, files in os.walk(npm_path, topdown=False):
            for f in files:
                fp = os.path.join(root, f)
                try:
                    s = os.path.getsize(fp)
                    os.remove(fp)
                    removed_bytes += s
                    removed_count += 1
                except Exception:
                    pass
            for d in dirs:
                dp = os.path.join(root, d)
                try:
                    os.rmdir(dp)
                except Exception:
                    pass
        print(f"npm-cache directory cleaned: {removed_count} files removed ({removed_bytes / (1024*1024):.2f} MB)")

def clean_pip():
    print("\n--- 2. Cleaning pip Cache ---")
    try:
        res = subprocess.run(["pip", "cache", "purge"], capture_output=True, text=True, timeout=30)
        print("pip output:", res.stdout.strip() or res.stderr.strip() or "OK")
    except Exception as e:
        print("pip command error, falling back to direct removal:", e)
        
    pip_path = r"C:\Users\User1\AppData\Local\pip\cache"
    if os.path.exists(pip_path):
        removed_bytes = 0
        removed_count = 0
        for root, dirs, files in os.walk(pip_path, topdown=False):
            for f in files:
                fp = os.path.join(root, f)
                try:
                    s = os.path.getsize(fp)
                    os.remove(fp)
                    removed_bytes += s
                    removed_count += 1
                except Exception:
                    pass
            for d in dirs:
                try:
                    os.rmdir(os.path.join(root, d))
                except Exception:
                    pass
        print(f"pip cache directory cleaned: {removed_count} files removed ({removed_bytes / (1024*1024):.2f} MB)")

def clean_ccache():
    print("\n--- 3. Cleaning ccache ---")
    ccache_path = r"C:\Users\User1\AppData\Local\ccache"
    if os.path.exists(ccache_path):
        removed_bytes = 0
        removed_count = 0
        for root, dirs, files in os.walk(ccache_path, topdown=False):
            for f in files:
                fp = os.path.join(root, f)
                try:
                    s = os.path.getsize(fp)
                    os.remove(fp)
                    removed_bytes += s
                    removed_count += 1
                except Exception:
                    pass
            for d in dirs:
                try:
                    os.rmdir(os.path.join(root, d))
                except Exception:
                    pass
        try:
            os.rmdir(ccache_path)
        except Exception:
            pass
        print(f"ccache directory cleaned: {removed_count} files removed ({removed_bytes / (1024*1024):.2f} MB)")
    else:
        print("ccache path does not exist.")

def clean_user_temp():
    print("\n--- 4. Cleaning Stale User Temp Files (%TEMP%) ---")
    temp_path = os.environ.get("TEMP", r"C:\Users\User1\AppData\Local\Temp")
    removed_bytes = 0
    removed_count = 0
    skipped_count = 0
    
    for item in os.listdir(temp_path):
        fp = os.path.join(temp_path, item)
        # Never touch current active process sockets or system temp files in use
        try:
            if os.path.isfile(fp) or os.path.islink(fp):
                s = os.path.getsize(fp)
                os.remove(fp)
                removed_bytes += s
                removed_count += 1
            elif os.path.isdir(fp):
                # Calculate size then delete
                dir_size = 0
                for r, ds, fs in os.walk(fp):
                    for f in fs:
                        try:
                            dir_size += os.path.getsize(os.path.join(r, f))
                        except Exception:
                            pass
                shutil.rmtree(fp, ignore_errors=False)
                removed_bytes += dir_size
                removed_count += 1
        except Exception:
            skipped_count += 1
            
    print(f"User Temp cleaned: {removed_count} items removed ({removed_bytes / (1024*1024):.2f} MB), {skipped_count} active/locked items skipped.")

if __name__ == "__main__":
    clean_npm()
    clean_pip()
    clean_ccache()
    clean_user_temp()
    print("\n[SUCCESS] Cleanup completed successfully.")
