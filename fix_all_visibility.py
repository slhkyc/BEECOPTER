import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Remove style="opacity: 0; ..." from the main wrapper div
            new_content = re.sub(r'class="min-h-screen bg-white"\s+style="opacity:\s*0[^"]*"', 'class="min-h-screen bg-white"', content)
            new_content = re.sub(r'class="min-h-screen bg-white"\s+style="opacity:0[^"]*"', 'class="min-h-screen bg-white"', new_content)
            
            # Also generic opacities on sections
            new_content = re.sub(r'style="opacity:0;transform:translateY\(.*?\)"', '', new_content)
            new_content = re.sub(r'style="opacity:0;transform:scale\(.*?\)"', '', new_content)
            
            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Fixed final visibility in {path}")

