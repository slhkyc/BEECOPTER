import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Remove Next.js hydration scripts
            content = re.sub(r'<script src="/_next/static/chunks/.*?" async=""></script>', '', content)
            content = re.sub(r'<script src="/_next/static/chunks/.*?" async></script>', '', content)
            content = re.sub(r'<script src="/_next/static/chunks/.*?"></script>', '', content)
            content = re.sub(r'<link rel="preload" href="/_next/static/chunks/.*?" as="script".*?/>', '', content)
            content = re.sub(r'<link rel="preload" as="script".*?href="/_next/static/chunks/.*?".*?/>', '', content)
            content = re.sub(r'<script src="/_next/static/chunks/a6dad97d9634a72d.js" noModule=""></script>', '', content)
            
            # 2. Fix CSS path
            # Remove any complex _next CSS paths and use /style.css
            content = re.sub(r'<link rel="stylesheet" href="/_next/static/chunks/95a972498f5a75ee\.css".*?/>', '<link rel="stylesheet" href="/style.css" />', content)
            content = re.sub(r'<link rel="stylesheet" href="/_next/static/css/.*?\.css".*?/>', '<link rel="stylesheet" href="/style.css" />', content)
            
            # 3. Fix Logo
            # Remove srcSet entirely and set src to /assets/logo.png
            content = re.sub(r'srcSet="[^"]*logo\.webp[^"]*"', '', content)
            content = re.sub(r'srcSet="[^"]*logo\.png[^"]*"', '', content)
            content = re.sub(r'src="/_next/image\?url=%2Fimages%2Flogo\.webp[^"]*"', 'src="/assets/logo.png"', content)
            content = re.sub(r'src="/_next/image\?url=%2Fassets%2Flogo\.webp[^"]*"', 'src="/assets/logo.png"', content)
            content = content.replace('/assets/logo.webp', '/assets/logo.png')
            content = content.replace('/images/logo.webp', '/assets/logo.png')
            
            # 4. Remove leftover Next.js meta/scripts that might cause issues
            content = re.sub(r'<script>\(self\.__next_f=.*?</script>', '', content, flags=re.DOTALL)
            content = re.sub(r'<script>self\.__next_f\.push\(.*?</script>', '', content, flags=re.DOTALL)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

print("Site-wide cleanup: Hydration scripts removed, CSS and Logo paths fixed.")
