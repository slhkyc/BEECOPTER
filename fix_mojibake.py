import os

replacements = {
    'Ã¼': 'ü',
    'Ä±': 'ı',
    'Ã¶': 'ö',
    'Ã§': 'ç',
    'ÅŸ': 'ş',
    'ÄŸ': 'ğ',
    'Ãœ': 'Ü',
    'Ä°': 'İ',
    'Ã–': 'Ö',
    'Ã‡': 'Ç',
    'Åž': 'Ş',
    'Äž': 'Ğ'
}

root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html') or file.endswith('.css') or file.endswith('.js'):
            path = os.path.join(root, file)
            with open(path, 'rb') as f:
                content = f.read()
            
            try:
                # Try to decode as utf-8 first
                text = content.decode('utf-8')
                # If it works, check for mojibake patterns that might be embedded
                for old, new in replacements.items():
                    text = text.replace(old, new)
                
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(text)
                print(f"Cleaned {path}")
            except UnicodeDecodeError:
                # If it's not utf-8, maybe it's latin-1?
                try:
                    text = content.decode('iso-8859-1')
                    with open(path, 'w', encoding='utf-8') as f:
                        f.write(text)
                    print(f"Converted {path} from Latin-1 to UTF-8")
                except:
                    print(f"Could not fix encoding for {path}")

