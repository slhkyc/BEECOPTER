import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Fix Missing Head and Meta
            if '<head>' not in content:
                # Add it back
                content = content.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>BeeCopter</title>')
            
            # 2. Fix Broken Image Tags (missing > before </a> or elsewhere)
            # Find <img ... that doesn't end with >
            content = re.sub(r'<img ([^>]*?)(?=<div|</a>|/nav|</header)', r'<img \1>', content)
            
            # 3. Ensure CSS is there
            if '/style.css' not in content:
                content = content.replace('</head>', '<link rel="stylesheet" href="/style.css">\n</head>')
            
            # 4. Fix Turkish characters if they were somehow replaced by escapes
            # (Though they looked okay in view_file, maybe they are corrupted in some files)
            # No, better leave them if they look okay.
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

print("Surgical repair done.")
