import os
import shutil

source_dir = '/Users/beecopter/Desktop/WEB EKLE'
dest_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/assets'

count = 0
for root, dirs, files in os.walk(source_dir):
    for file in files:
        if file.startswith('.'):
            continue
        source_path = os.path.join(root, file)
        dest_path = os.path.join(dest_dir, file)
        
        # Copy file, overwriting if exists
        shutil.copy2(source_path, dest_path)
        print(f"Copied {file} to assets/")
        count += 1

print(f"Total {count} high-res images copied.")
