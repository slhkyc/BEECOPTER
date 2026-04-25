import os
import re
root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            # Fix the specific broken logo tag
            content = re.sub(r'<img alt="BeeCopter"([^>]*?)(?=<a|/a)', r'<img alt="BeeCopter"\1>', content)
            # Ensure it has src
            if 'src="/assets/logo.png"' not in content and 'alt="BeeCopter"' in content:
                content = re.sub(r'alt="BeeCopter"([^>]*?)src="[^"]*"', r'alt="BeeCopter"\1src="/assets/logo.png"', content)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
print("Logo tags fixed.")
