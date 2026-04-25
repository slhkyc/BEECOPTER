import os
import re

search_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'

old_pattern_1 = re.compile(r'<div id=\"kurumsal-dropdown\" class=\"absolute left-0 right-0 top-\[calc\(100%\+0\.5rem\)\] opacity-0 pointer-events-none transition-all duration-200 bg-white/95 backdrop-blur-xl rounded-2xl shadow-xl ring-1 ring-zinc-200/50 p-6 z-50 transform -translate-y-2\">.*?</div></div>', re.DOTALL)

old_pattern_2 = re.compile(r'<div id=\"kurumsal-dropdown\" class=\"absolute left-0 right-0 opacity-0 pointer-events-none transition-all duration-200 bg-white/95 backdrop-blur-xl rounded-2xl shadow-xl ring-1 ring-zinc-200/50 p-6 z-50 transform -translate-y-2\" style=\"top: 100%; margin-top: 0\.5rem;\">.*?</div></div>', re.DOTALL)

# In case the grid-cols-3 div inside didn't match the dotall properly:
fallback_pattern = re.compile(r'<div id=\"kurumsal-dropdown\".*?</div>\s*</div>', re.DOTALL)

dropdown_html = """
<style>
  #kurumsal-dropdown {
    position: absolute;
    top: 100%;
    left: 0;
    right: 0;
    margin-top: 0.5rem;
    background-color: rgba(255, 255, 255, 0.98);
    backdrop-filter: blur(24px);
    border-radius: 1rem;
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    border: 1px solid rgba(228, 228, 231, 0.5);
    padding: 1.5rem;
    z-index: 50;
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 2rem;
    transition: all 0.3s ease-out;
  }
  #kurumsal-dropdown.hidden-dropdown {
    opacity: 0;
    pointer-events: none;
    transform: translateY(-10px);
  }
  #kurumsal-dropdown.visible-dropdown {
    opacity: 1;
    pointer-events: auto;
    transform: translateY(0);
  }
  .dropdown-item {
    display: block;
    padding: 1rem;
    border-radius: 0.75rem;
    transition: background-color 0.2s;
    text-decoration: none;
  }
  .dropdown-item:hover {
    background-color: rgba(244, 244, 245, 0.8);
  }
  .dropdown-title {
    font-weight: 600;
    color: #18181b;
    transition: color 0.2s;
    font-size: 1.1rem;
  }
  .dropdown-item:hover .dropdown-title {
    color: #F39C12;
  }
  .dropdown-desc {
    font-size: 0.875rem;
    color: #71717a;
    margin-top: 0.25rem;
  }
</style>
<div id="kurumsal-dropdown" class="hidden-dropdown">
    <a href="/hakkimizda" class="dropdown-item">
      <div class="dropdown-title">Hakkımızda</div>
      <div class="dropdown-desc">Bizi tanıyın</div>
    </a>
    <a href="/sss" class="dropdown-item">
      <div class="dropdown-title">SSS</div>
      <div class="dropdown-desc">Sık sorulan sorular</div>
    </a>
    <a href="/referanslar" class="dropdown-item">
      <div class="dropdown-title">Referanslar</div>
      <div class="dropdown-desc">Başarı hikayelerimiz</div>
    </a>
</div>
"""

count = 0
for root, dirs, files in os.walk(search_dir):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Remove any existing dropdown HTML first
            content = fallback_pattern.sub('', content)
            
            # Now inject the new dropdown HTML right before </nav>
            if '</nav>' in content:
                content = content.replace('</nav>', f'{dropdown_html}</nav>')
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                count += 1

print(f"Updated dropdown in {count} files with custom CSS.")
