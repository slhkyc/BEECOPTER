import re

path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/hakkimizda/index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Dropdown CSS
dropdown_css = '''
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
'''
content = content.replace('</head>', f'{dropdown_css}\n</head>')

# 2. Dropdown HTML
dropdown_html = '''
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
'''
content = content.replace('</nav>', f'{dropdown_html}\n</nav>')

# 3. Visibility and Year Colors
content = re.sub(r'style="opacity:0;transform:translateY\(.*?\)"', '', content)
content = re.sub(r'style="opacity:0;transform:scale\(.*?\)"', '', content)
content = content.replace('text-zinc-100', 'text-zinc-500')

# 4. Image Fix
content = content.replace('/images/DSCF9745.JPG', '/assets/DSCF9745.JPG')

# 5. JS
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
content = content.replace('</body>', f'{script}\n</body>')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Hakkımızda restored and fixed.")
