import os
import re

mapping = {
    "ANKARA logosu": "ANKARA.png",
    "AsfatLogo logosu": "AsfatLogo.png",
    "Katman 1 logosu": "Katman_1.png",
    "Katman 2 logosu": "Katman_2.png",
    "OYAK logo.svg logosu": "OYAK_logo.svg.png",
    "Rheinmetall Logo 2021.svg logosu": "Rheinmetall_Logo_2021.svg.png",
    "assan group logo logosu": "assan_group_logo.png",
    "ayd otomotiv endustri sanayi ve ticaret a s logo png seeklogo 405801 logosu": "ayd-otomotiv-endustri-sanayi-ve-ticaret-a-s-logo-png_seeklogo-405801.png",
    "download 1 logosu": "download-1.png",
    "download 4 logosu": "download-4.png",
    "download 7 logosu": "download-7.png",
    "download logosu": "download.png",
    "İletişim Başkanlığı logosu": "iletisim-baskanligi-logo.png",
    "images logosu": "images.png",
    "inogen energy dark logosu": "inogen-energy-dark.png",
    "kale savunma jpg 20190624175820 logosu": "kale-savunma-jpg-20190624175820.png",
    "kurumsal 19 logo 2 logosu": "kurumsal_19_logo_2.png",
    "logo primary logosu": "logo-primary.png",
    "logo white 1 logosu": "logo_white-1.png",
    "mbnWZ9Pbiryq4ZXcBIep logosu": "mbnWZ9Pbiryq4ZXcBIep.png",
    "mvd makina sanayi a s591302 logosu": "mvd-makina-sanayi-a-s591302.png",
    "ova un konyaticari logosu": "ova-un-konyaticari.png",
    "single logo logosu": "single-logo.png",
    "turkiye cumhuriyeti kultur ve turizm bakanligi logo png seeklogo 362413 logosu": "turkiye-cumhuriyeti-kultur-ve-turizm-bakanligi-logo-png_seeklogo-362413.png",
    "twitter image logosu": "twitter-image.png",
    "white logo logosu": "white-logo.png"
}

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            modified = False
            for alt, filename in mapping.items():
                pattern = f'alt="{alt}"'
                if pattern in content:
                    # Replace the src which is currently /assets/logo.png
                    # We need to find the src attribute in the same tag as this alt
                    # Use regex to find <img ... alt="alt" ... src="/assets/logo.png" ... >
                    # or variations.
                    
                    # Simplest: find the tag containing the alt and replace logo.png with filename
                    def replacer(match):
                        tag = match.group(0)
                        if 'src="/assets/logo.png"' in tag:
                            return tag.replace('src="/assets/logo.png"', f'src="/assets/{filename}"')
                        return tag
                    
                    content = re.sub(rf'<img [^>]*?alt="{re.escape(alt)}"[^>]*?>', replacer, content)
                    modified = True
            
            if modified:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Restored logos in {path}")

print("Referans logos restored.")
