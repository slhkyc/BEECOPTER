import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/store/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix the Load More button area
load_more_pattern = re.compile(r'<div class="mt-12 text-center">.*?Daha Fazla Ürün.*?</button></div>', re.DOTALL)
new_load_more = '<div class="mt-12 text-center" id="load-more-container" style="display: none;"><button id="load-more-btn" type="button" class="inline-flex items-center gap-2 rounded-full border border-zinc-200 bg-white px-8 py-3.5 text-sm font-bold text-black transition-all hover:border-black hover:shadow-lg">Daha fazla ürün yükle<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus h-4 w-4"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg></button></div>'
content = load_more_pattern.sub(new_load_more, content)

# 2. Fix Filter Buttons (they might be missing IDs or classes)
# Let's ensure the categories are correct
filters_area_start = '<div class="scrollbar-hide flex gap-2 overflow-x-auto py-4 sm:py-5 pl-4 pr-4'
if filters_area_start in content:
    start_idx = content.find(filters_area_start)
    end_idx = content.find('</div>', start_idx + len(filters_area_start))
    
    new_filters = """
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-900 text-white ring-2 ring-zinc-900 ring-offset-2">Tümü</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Drone</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Kamera</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Gimbal</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Aksesuar</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">İkinci El</button>
    """
    # Find the closing tag of the inner div if it exists or just replace everything inside the buttons div
    # Actually, the buttons are children of the scrollbar-hide div.
    content = content[:content.find('>', start_idx)+1] + new_filters + content[end_idx:]

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Store final fix applied.")
