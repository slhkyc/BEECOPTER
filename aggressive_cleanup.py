import os
import re

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Aggressive Script/Preload Removal
            content = re.sub(r'<script.*?</script>', lambda m: '' if '/_next/' in m.group(0) or 'self.__next_f' in m.group(0) else m.group(0), content, flags=re.DOTALL)
            content = re.sub(r'<link rel="preload".*?/>', lambda m: '' if '/_next/' in m.group(0) else m.group(0), content, flags=re.DOTALL)
            
            # 2. Fix CSS - make it super simple
            content = re.sub(r'<link rel="stylesheet".*?/>', '', content)
            # Add back the only one we need
            content = content.replace('</head>', '<link rel="stylesheet" href="/style.css" />\n</head>')
            
            # 3. Fix Logos and Images
            # Remove all srcSet and data-nimg
            content = re.sub(r'srcSet="[^"]*"', '', content)
            content = re.sub(r'data-nimg="[^"]*"', '', content)
            
            # Fix specific logo URLs
            content = re.sub(r'src="[^"]*logo\.(webp|png|jpg|jpeg)[^"]*"', 'src="/assets/logo.png"', content)
            
            # Fix other images that might be using Next.js proxy
            def fix_img_src(match):
                src = match.group(1)
                if '_next/image?url=' in src:
                    # Extract the actual path
                    # url=%2Fpath%2Fto%2Fimg.jpg
                    actual_path_match = re.search(r'url=(%2F[^&]+)', src)
                    if actual_path_match:
                        import urllib.parse
                        actual_path = urllib.parse.unquote(actual_path_match.group(1))
                        # If it's a known asset, use it
                        basename = os.path.basename(actual_path)
                        return f'src="/assets/{basename}"'
                return f'src="{src}"'

            content = re.sub(r'src="([^"]+)"', fix_img_src, content)

            # 4. Remove all style="opacity:0..."
            content = re.sub(r'style="opacity:\s*0[^"]*"', '', content)
            content = re.sub(r'style="opacity:0[^"]*"', '', content)
            content = re.sub(r'transform:translateY\(.*?\)', '', content)
            content = re.sub(r'transform:scale\(.*?\)', '', content)
            
            # Add back the dropdown script which we need
            script = '''
<script>
document.addEventListener('DOMContentLoaded', () => {
    const dropdownBtn = document.querySelector('nav button');
    const dropdown = document.getElementById('kurumsal-dropdown');
    if (dropdownBtn && dropdown) {
        dropdownBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            dropdown.classList.toggle('hidden-dropdown');
            dropdown.classList.toggle('visible-dropdown');
        });
        document.addEventListener('click', () => {
            dropdown.classList.add('hidden-dropdown');
            dropdown.classList.remove('visible-dropdown');
        });
    }
});
</script>
'''
            if '/hakkimizda' in path or '/sss' in path:
                 if 'kurumsal-dropdown' in content and '<script>' not in content:
                     content = content.replace('</body>', f'{script}\n</body>')

            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

print("Aggressive cleanup done.")
