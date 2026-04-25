import re
import os
import urllib.parse
import urllib.request
from bs4 import BeautifulSoup
import requests

base_url = "https://beecopter.com.tr"
work_dir = "/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica"
assets_dir = os.path.join(work_dir, "assets")

if not os.path.exists(assets_dir):
    os.makedirs(assets_dir)

with open(os.path.join(work_dir, "index.html"), "r") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, "html.parser")

# 1. Download CSS
css_link = soup.find('link', rel='stylesheet')
if css_link and css_link['href']:
    css_url = urllib.parse.urljoin(base_url, css_link['href'])
    print(f"Downloading CSS from {css_url}")
    response = requests.get(css_url)
    if response.status_code == 200:
        with open(os.path.join(work_dir, "style.css"), "w") as f:
            f.write(response.text)
    css_link['href'] = "style.css"

# 2. Extract and download Images
# Sitenin _next/image formatli gorsellerini gercek yollarindan indirecegiz.
# Next.js image url format: /_next/image?url=%2Fimages%2Flogo.webp&w=384&q=75
image_count = 0
for img in soup.find_all('img'):
    src = img.get('src')
    if src:
        # Check if it's a Next.js optimized image
        if src.startswith('/_next/image'):
            parsed = urllib.parse.urlparse(src)
            qs = urllib.parse.parse_qs(parsed.query)
            if 'url' in qs:
                real_path = qs['url'][0] # e.g. /images/logo.webp
                full_url = urllib.parse.urljoin(base_url, real_path)
                
                # Create a safe filename
                filename = os.path.basename(urllib.parse.unquote(real_path))
                if not filename:
                    filename = f"image_{image_count}.png"
                
                # If there's a path like /ANA SAYFA/BEECOPTER TASARIM.png, just use the basename
                local_path = os.path.join(assets_dir, filename)
                local_rel_path = f"assets/{filename}"
                
                try:
                    if not os.path.exists(local_path):
                        print(f"Downloading {full_url}")
                        img_res = requests.get(full_url)
                        if img_res.status_code == 200:
                            with open(local_path, "wb") as f:
                                f.write(img_res.content)
                except Exception as e:
                    print(f"Failed to download {full_url}: {e}")
                
                img['src'] = local_rel_path
                # Clean up srcSet if it exists, replace with normal src to simplify
                if img.get('srcset'):
                    del img['srcset']
                if img.get('srcSet'):
                    del img['srcSet']
                if img.get('sizes'):
                    del img['sizes']
        else:
            # Normal src
            full_url = urllib.parse.urljoin(base_url, src)
            filename = os.path.basename(urllib.parse.urlparse(src).path)
            local_path = os.path.join(assets_dir, filename)
            local_rel_path = f"assets/{filename}"
            
            try:
                if not os.path.exists(local_path):
                    print(f"Downloading {full_url}")
                    img_res = requests.get(full_url)
                    if img_res.status_code == 200:
                        with open(local_path, "wb") as f:
                            f.write(img_res.content)
            except Exception as e:
                print(f"Failed to download {full_url}: {e}")
            
            img['src'] = local_rel_path

    image_count += 1

# Clean up scripts
for script in soup.find_all('script'):
    if not script.get('src'):
        script.decompose() # Remove inline scripts containing Next.js __next_f stuff
    elif script.get('src', '').startswith('/_next/static/'):
        script.decompose()

# Add our custom script
new_script = soup.new_tag("script")
new_script['src'] = "script.js"
soup.body.append(new_script)

with open(os.path.join(work_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(str(soup))

print("Asset processing complete.")
