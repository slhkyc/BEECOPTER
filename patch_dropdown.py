import os
import glob

dropdown_html = """
<div id="kurumsal-dropdown" class="absolute left-0 right-0 opacity-0 pointer-events-none transition-all duration-200 bg-white/95 backdrop-blur-xl rounded-2xl shadow-xl ring-1 ring-zinc-200/50 p-6 z-50 transform -translate-y-2" style="top: 100%; margin-top: 0.5rem;">
  <div class="grid grid-cols-3 gap-8">
    <a href="/hakkimizda" class="group block p-4 rounded-xl hover:bg-zinc-50 transition-colors">
      <div class="font-heading font-semibold text-zinc-900 group-hover:text-[#F39C12]">Hakkımızda</div>
      <div class="text-sm text-zinc-500 mt-1">Bizi tanıyın</div>
    </a>
    <a href="/sss" class="group block p-4 rounded-xl hover:bg-zinc-50 transition-colors">
      <div class="font-heading font-semibold text-zinc-900 group-hover:text-[#F39C12]">SSS</div>
      <div class="text-sm text-zinc-500 mt-1">Sık sorulan sorular</div>
    </a>
    <a href="/referanslar" class="group block p-4 rounded-xl hover:bg-zinc-50 transition-colors">
      <div class="font-heading font-semibold text-zinc-900 group-hover:text-[#F39C12]">Referanslar</div>
      <div class="text-sm text-zinc-500 mt-1">Başarı hikayelerimiz</div>
    </a>
  </div>
</div>
"""

search_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

for root, dirs, files in os.walk(search_dir):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Avoid injecting multiple times
            if 'id="kurumsal-dropdown"' not in content:
                # Find the end of the <nav> tag. The best way is to find the closing div of the flex container that holds the links, or just place it right inside the <nav> at the end before </nav>
                content = content.replace('</nav>', f'{dropdown_html}</nav>')
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Patched {filepath}")
