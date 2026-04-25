import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Remove opacity:0 and transform:translateY from main containers
            # Common patterns:
            # opacity:0;transform:translateY(12px)
            # opacity:0;transform:translateY(-20px)
            # opacity:0;transform:translateY(20px)
            
            new_content = re.sub(r'style="opacity:0;transform:translateY\(.*?\)"', '', content)
            new_content = re.sub(r'style="opacity:0;transform:translateY\(.*?\);"', '', new_content)
            # Also handle variations with spaces
            new_content = re.sub(r'style="\s*opacity\s*:\s*0\s*;\s*transform\s*:\s*translateY\(.*?\)\s*;?\s*"', '', new_content)
            
            # Specific fix for the main wrapper div which often has opacity: 0
            new_content = new_content.replace('style="opacity: 0; transform: translateY(12px);"', '')
            new_content = new_content.replace('style="opacity: 0; transform: translateY(-20px);"', '')
            
            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Fixed visibility in {path}")

