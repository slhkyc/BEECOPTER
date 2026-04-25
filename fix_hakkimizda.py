import re

path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/hakkimizda/index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix year colors in Timeline
# text-zinc-100 -> text-zinc-400
content = content.replace('text-zinc-100', 'text-zinc-400')

# 2. Fix remaining opacities
# style="opacity:0;transform:scale(0.95)"
content = re.sub(r'style="opacity:0;transform:scale\(0.95\)"', '', content)
# style="opacity:0;transform:translateY(20px)"
content = re.sub(r'style="opacity:0;transform:translateY\(20px\)"', '', content)
# style="opacity:0;transform:translateY(24px)"
content = re.sub(r'style="opacity:0;transform:translateY\(24px\)"', '', content)
# style="opacity:0;transform:translateY(16px)"
content = re.sub(r'style="opacity:0;transform:translateY\(16px\)"', '', content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Hakkımızda fixed (year colors and visibility).")
