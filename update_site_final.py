import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Update CSS path to /style.css
            content = re.sub(r'href="/_next/static/chunks/95a972498f5a75ee\.css"', 'href="/style.css"', content)
            content = re.sub(r'href="/_next/static/css/.*?\.css"', 'href="/style.css"', content)
            
            # 2. Update Logo path to assets/logo.png
            # Handle multiple variations of logo path
            content = content.replace('/assets/logo.webp', '/assets/logo.png')
            content = content.replace('/images/logo.webp', '/assets/logo.png')
            content = content.replace('srcSet="/_next/image?url=%2Fimages%2Flogo.webp.*? 2x"', '')
            content = content.replace('srcSet="/_next/image?url=%2Fassets%2Flogo.webp.*? 2x"', '')
            
            # 3. Specific visibility fixes for SSS and Hakkimizda if needed
            content = re.sub(r'style="opacity:0;transform:translateY\(.*?\)"', '', content)
            content = re.sub(r'style="opacity:0;transform:scale\(.*?\)"', '', content)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

print("Site-wide update: CSS paths, Logo paths, and Visibility fixed.")
