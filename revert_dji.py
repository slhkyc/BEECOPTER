import os

replacements = [
    ("Teknik\u003cbr/\u003e\u003cspan class=\"text-[#F39C12]\"\u003eServis\u003c/span\u003e\u003c/h1\u003e",
     "DJI\u003cbr/\u003e\u003cspan class=\"text-[#F39C12]\"\u003eTeknik Servis\u003c/span\u003e\u003c/h1\u003e"),
    ("Drone modelleri için onarım, bakım ve kalibrasyon. Orijinal",
     "DJI drone modelleri için onarım, bakım ve kalibrasyon. Orijinal"),
    ("Drone ve hava aracı modelleri için profesyonel özel teknik servis h",
     "DJI drone modelleri için profesyonel özel teknik servis h"),
]

root = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'
for r, d, fs in os.walk(root):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(r, f)
            if '/store/' in p:
                continue
            with open(p, 'r', encoding='utf-8') as fin:
                c = fin.read()
            original = c
            for old, new in replacements:
                c = c.replace(old, new)
            if c != original:
                with open(p, 'w', encoding='utf-8') as fout:
                    fout.write(c)
                print("Updated:", p)

print("Done.")
