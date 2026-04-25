import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/sss/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# The problematic area is right before the <section class="bg-zinc-50">
# It contains the extra questions.
# Let's find the end of our faq-container and the start of the next section.
# faq-container ends with </div></div></div></div> (nested levels)

bad_questions_area = re.compile(r'</div></div></div></div><div class="overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-md".*?</section>', re.DOTALL)

# We want to keep the closing tags of the sections.
# Let's be more precise.
# Find the start of the faq container.
start_marker = '<div id="faq-container"'
if start_marker in content:
    idx_start = content.find(start_marker)
    # Find the end of this div block (it's inside several others)
    # The structure we want to keep is:
    # <div class="space-y-4"><div id="faq-container" ...>...</div></div></div></div></section>
    
    # Let's just find the next <section
    next_section_idx = content.find('<section class="bg-zinc-50"', idx_start)
    
    # Everything between the end of faq-container and the next section should be just closing divs
    # Let's find the LAST </div> before the next section
    last_div_idx = content.rfind('</div>', idx_start, next_section_idx)
    
    # Actually, let's just replace the whole section content.
    section_start = '<section class="py-12 sm:py-16 lg:py-24">'
    if section_start in content:
        s_idx = content.find(section_start)
        e_idx = content.find('<section class="bg-zinc-50"', s_idx)
        
        # Extract faq_html from current content to reuse it
        faq_html_match = re.search(r'<div id="faq-container".*?>(.*?)</div>', content, re.DOTALL)
        if faq_html_match:
            faq_html = faq_html_match.group(0)
            
            # Rebuild the section
            new_section_content = f'''<section class="py-12 sm:py-16 lg:py-24"><div class="mx-auto max-w-4xl px-4 sm:px-6"><div class="mb-10 flex justify-center overflow-x-auto pb-2 [-webkit-overflow-scrolling:touch] sm:mb-12 sm:flex-wrap sm:overflow-visible sm:pb-0"><div class="flex min-w-0 gap-2 sm:flex-wrap sm:justify-center" id="faq-filters">
    <button type="button" data-filter="Genel" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-900 text-white">Genel</button>
    <button type="button" data-filter="Prodüksiyon" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Prodüksiyon</button>
    <button type="button" data-filter="Teknik Servis" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Teknik Servis</button>
    <button type="button" data-filter="Store" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Store</button>
</div></div><div class="space-y-4">{faq_html}</div></div></section>'''
            
            content = content[:s_idx] + new_section_content + content[e_idx:]

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("SSS cleaned up.")
