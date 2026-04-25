import os
import re
root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            if '<head>' in content:
                if '<meta charset="utf-8">' not in content and '<meta charset="UTF-8">' not in content:
                    content = content.replace('<head>', '<head>\n<meta charset="utf-8">')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
print("Charset fixed.")
