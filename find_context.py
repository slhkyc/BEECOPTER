import sys
content = open("/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/index.html").read()
idx = content.find("BEECOPTER_TASARIM.png")
if idx != -1:
    print(content[idx-1000:idx+500])
else:
    print("Not found")
