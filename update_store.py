import os
import shutil
import re

source_dir = '/Users/beecopter/Desktop/STORE'
dest_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/assets/store'
html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/store/index.html'

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

# 1. Process files
products_html = []
files = os.listdir(source_dir)
# Sort to have consistent output
files.sort()

for filename in files:
    if filename.startswith('.'):
        continue
    
    source_path = os.path.join(source_dir, filename)
    
    # Clean filename for the URL to avoid spaces and weird characters
    clean_filename = filename.replace(' ', '_').replace('İ', 'i').replace('i̇', 'i')
    dest_path = os.path.join(dest_dir, clean_filename)
    
    shutil.copy2(source_path, dest_path)
    
    # Extract name without extension
    name_without_ext = filename
    for ext in ['.jpg', '.jpeg', '.png', '.webp', '.avif']:
        name_without_ext = name_without_ext.replace(ext, '')
    
    # Format name: first letter uppercase, rest lowercase
    # Need to handle Turkish 'İ' properly. Python's lower() doesn't convert İ to i well.
    formatted_name = name_without_ext.replace('İ', 'i').lower()
    if formatted_name:
        formatted_name = formatted_name[0].upper() + formatted_name[1:]
    
    # Guess category
    cat = "sifir"
    if "mic" in formatted_name.lower() or "osmo" in formatted_name.lower():
        cat = "aksesuar"
    
    category_label = "Sıfır" if cat == "sifir" else "Aksesuar"

    product_html = f"""
<div class="product-item" data-category="{cat}" style="opacity: 1; transform: none; transition: all 0.3s ease;">
    <div class="group block overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-lg">
        <div class="relative aspect-[4/3] overflow-hidden bg-zinc-100 flex items-center justify-center">
            <img alt="{formatted_name}" loading="lazy" decoding="async" class="object-cover" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="/assets/store/{clean_filename}">
        </div>
        <div class="p-5">
            <p class="text-xs font-medium uppercase tracking-wider text-zinc-400">{category_label}</p>
            <h3 class="font-heading mt-1.5 text-lg font-bold text-black">{formatted_name}</h3>
        </div>
    </div>
</div>
"""
    products_html.append(product_html)

products_html_str = "\n".join(products_html)

# 2. Update HTML
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the grid content
# Find the <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-6 lg:grid-cols-3">
start_marker = '<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-6 lg:grid-cols-3">'
end_marker = '<div class="mt-12 text-center">'

if start_marker in content and end_marker in content:
    start_idx = content.find(start_marker) + len(start_marker)
    end_idx = content.find('</div>', content.find(end_marker) - 20) # find the closing div of the grid
    
    # It's safer to use regex to replace the content of that specific grid div
    pattern = re.compile(r'(<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-6 lg:grid-cols-3">).*?(</div>\s*<div class="mt-12 text-center">)', re.DOTALL)
    
    if pattern.search(content):
        content = pattern.sub(r'\1\n' + products_html_str + r'\n\2', content)

# 3. Add Filter JS Logic
filter_script = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    const filterButtons = document.querySelectorAll('.scrollbar-hide button');
    const products = document.querySelectorAll('.product-item');

    filterButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Update active button styling
            filterButtons.forEach(btn => {
                btn.classList.remove('bg-zinc-900', 'text-white', 'ring-2', 'ring-zinc-900', 'ring-offset-2');
                btn.classList.add('bg-zinc-100', 'text-zinc-600', 'hover:bg-zinc-200');
            });
            button.classList.remove('bg-zinc-100', 'text-zinc-600', 'hover:bg-zinc-200');
            button.classList.add('bg-zinc-900', 'text-white', 'ring-2', 'ring-zinc-900', 'ring-offset-2');

            // Filter products
            const filterValue = button.innerText.trim();
            
            products.forEach(product => {
                const category = product.getAttribute('data-category');
                let shouldShow = false;
                
                if (filterValue === 'Tümü') {
                    shouldShow = true;
                } else if (filterValue === 'Sıfır Ürünler' && category === 'sifir') {
                    shouldShow = true;
                } else if (filterValue === 'Aksesuarlar' && category === 'aksesuar') {
                    shouldShow = true;
                } else if (filterValue === 'İkinci El' && category === 'ikinciel') {
                    shouldShow = true;
                } else if (filterValue === 'Yedek Parça' && category === 'yedek') {
                    shouldShow = true;
                }

                if (shouldShow) {
                    product.style.display = 'block';
                    setTimeout(() => {
                        product.style.opacity = '1';
                        product.style.transform = 'translateY(0)';
                    }, 50);
                } else {
                    product.style.opacity = '0';
                    product.style.transform = 'translateY(10px)';
                    setTimeout(() => {
                        product.style.display = 'none';
                    }, 300);
                }
            });
        });
    });
});
</script>
"""

if 'const filterButtons = document.querySelectorAll' not in content:
    content = content.replace('</body>', f'{filter_script}\n</body>')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Added {len(products_html)} products and filter logic.")
