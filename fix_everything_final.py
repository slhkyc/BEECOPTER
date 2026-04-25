import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Clean Head - Remove ALL preloads and scripts that mention _next
            lines = content.split('\n')
            new_lines = []
            for line in lines:
                if '_next' in line and ('<link' in line or '<script' in line):
                    continue
                if 'self.__next_f' in line:
                    continue
                new_lines.append(line)
            content = '\n'.join(new_lines)
            
            # 2. Fix CSS - Ensure only one clean link to /style.css
            content = re.sub(r'<link rel="stylesheet".*?/>', '', content)
            content = content.replace('</head>', '<link rel="stylesheet" href="/style.css" type="text/css">\n</head>')
            
            # 3. Fix Logo - Replace all <img> src that look like logos
            # Also remove srcSet
            def fix_logo(match):
                attrs = match.group(1)
                # Remove srcSet
                attrs = re.sub(r'srcSet="[^"]*"', '', attrs)
                # Set src
                if 'logo' in attrs.lower():
                    attrs = re.sub(r'src="[^"]*"', 'src="/assets/logo.png"', attrs)
                return f'<img {attrs}'

            content = re.sub(r'<img (.*?)>', fix_logo, content, flags=re.IGNORECASE)
            
            # 4. Final Polish: Ensure no opacity:0 or transform remains
            content = content.replace('style="opacity:0;transform:translateY(12px)"', '')
            content = content.replace('style="opacity:0;transform:translateY(-20px)"', '')
            content = content.replace('style="opacity:0;transform:translateY(20px)"', '')
            content = content.replace('style="opacity: 0; transform: translateY(12px);"', '')
            content = content.replace('style="opacity: 0; transform: translateY(-20px);"', '')
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

print("Final cleanup completed.")
