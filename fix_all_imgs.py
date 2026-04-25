import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Find any <img ... that doesn't end with >
            # This is tricky because an img tag can span multiple lines.
            # We look for <img and then the next character that is not part of the tag
            # actually, let's just make sure every <img has a corresponding >
            
            new_content = ""
            pos = 0
            while True:
                start = content.find('<img', pos)
                if start == -1:
                    new_content += content[pos:]
                    break
                new_content += content[pos:start]
                
                # Find the end of this tag
                end = content.find('>', start)
                # But wait, maybe it's missing.
                # If there's another '<' before '>', or if it's too far, it's missing.
                next_tag = content.find('<', start + 1)
                
                if end == -1 or (next_tag != -1 and next_tag < end):
                    # Missing >. We need to insert it.
                    # Usually it's before the next < or before whitespace followed by something else.
                    # In our case it's usually at the end of the attributes.
                    # Let's find the most likely end.
                    # It's usually before the next tag starts.
                    if next_tag != -1:
                        tag_content = content[start:next_tag].strip()
                        new_content += tag_content + '>'
                        pos = next_tag
                    else:
                        new_content += content[start:] + '>'
                        break
                else:
                    new_content += content[start:end+1]
                    pos = end + 1
            
            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Fixed images in {path}")

print("Image tags fixed.")
