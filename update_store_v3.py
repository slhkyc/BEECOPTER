import os
import shutil

source_dir = '/Users/beecopter/Desktop/STORE'
dest_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/assets/store'
html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/store/index.html'

# 1. Process files and categorize
products_html = []
files = os.listdir(source_dir)
files.sort()

for filename in files:
    if filename.startswith('.'):
        continue
    
    clean_filename = filename.replace(' ', '_').replace('İ', 'i').replace('i̇', 'i')
    
    name_without_ext = filename
    for ext in ['.jpg', '.jpeg', '.png', '.webp', '.avif']:
        name_without_ext = name_without_ext.replace(ext, '')
    
    formatted_name = name_without_ext.replace('İ', 'i').lower()
    if formatted_name:
        formatted_name = formatted_name[0].upper() + formatted_name[1:]
    
    # Improved Categorization
    cat = "aksesuar"
    fname_lower = formatted_name.lower()
    if any(x in fname_lower for x in ["air", "avata", "lito", "matrice", "mavic", "mini", "neo", "dji-mini"]):
        cat = "drone"
    elif any(x in fname_lower for x in ["osmo", "action", "360", "kamera"]):
        cat = "kamera"
    elif any(x in fname_lower for x in ["rs-5", "gimbal", "rs5"]):
        cat = "gimbal"
    elif any(x in fname_lower for x in ["mic"]):
        cat = "aksesuar"
    
    cat_label_map = {
        "drone": "Drone",
        "kamera": "Kamera",
        "gimbal": "Gimbal",
        "aksesuar": "Aksesuar"
    }
    category_label = cat_label_map.get(cat, "Aksesuar")

    product_html = f"""
<div class="product-item" data-category="{cat}" style="display: none; opacity: 0; transform: translateY(10px); transition: all 0.3s ease;">
    <div class="group block overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-lg">
        <div class="relative aspect-[4/3] overflow-hidden bg-zinc-100 flex items-center justify-center p-8">
            <img alt="{formatted_name}" loading="lazy" decoding="async" class="object-contain" style="height: 100%; width: 100%; object-fit: contain; color: transparent;" src="/assets/store/{clean_filename}">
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

# Replace Filter Buttons Area
old_filters_start = '<div class="scrollbar-hide flex gap-2 overflow-x-auto py-4 sm:py-5 pl-4 pr-4 [scrollbar-width:none] [-webkit-overflow-scrolling:touch]">'
old_filters_end = '</div></div></section>'
if old_filters_start in content:
    idx_start = content.find(old_filters_start)
    idx_end = content.find(old_filters_end, idx_start) + len('</div>') # end of buttons div
    
    new_filters_html = old_filters_start + """
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-900 text-white ring-2 ring-zinc-900 ring-offset-2">Tümü</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Drone</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Kamera</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Gimbal</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Aksesuar</button>
    <button type="button" class="whitespace-nowrap rounded-full px-6 py-2.5 text-sm font-semibold transition-all bg-zinc-100 text-zinc-600 hover:bg-zinc-200">İkinci El</button>
    """
    content = content[:idx_start] + new_filters_html + content[idx_end:]

# Replace Grid Content
grid_start = '<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-6 lg:grid-cols-3">'
grid_end = '<div class="mt-12 text-center" id="load-more-container">'
if grid_start in content and grid_end in content:
    idx_s = content.find(grid_start) + len(grid_start)
    idx_e = content.find(grid_end)
    # find the last </div> before load-more-container
    idx_e_actual = content.rfind('</div>', idx_s, idx_e)
    content = content[:idx_s] + "\n" + products_html_str + "\n" + content[idx_e_actual:]

# The Load More button and Script are already in place or will be updated correctly now.
# Let's ensure the script is fresh.
script_pattern = r'<script>\s*document\.addEventListener\(\'DOMContentLoaded\', \(\) => \{.*?\}\);\s*</script>'
new_script = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    const filterButtons = document.querySelectorAll('.scrollbar-hide button');
    const products = document.querySelectorAll('.product-item');
    const loadMoreBtn = document.getElementById('load-more-btn');
    const loadMoreContainer = document.getElementById('load-more-container');
    
    let currentLimit = 12;
    let activeFilter = 'Tümü';

    function updateVisibility() {
        let visibleCount = 0;
        let totalMatching = 0;

        products.forEach(product => {
            const category = product.getAttribute('data-category');
            let matches = false;

            if (activeFilter === 'Tümü') {
                matches = true;
            } else if (activeFilter === 'Drone' && category === 'drone') {
                matches = true;
            } else if (activeFilter === 'Kamera' && category === 'kamera') {
                matches = true;
            } else if (activeFilter === 'Gimbal' && category === 'gimbal') {
                matches = true;
            } else if (activeFilter === 'Aksesuar' && category === 'aksesuar') {
                matches = true;
            } else if (activeFilter === 'İkinci El' && category === 'ikinciel') {
                matches = true;
            }

            if (matches) {
                totalMatching++;
                if (visibleCount < currentLimit) {
                    product.style.display = 'block';
                    setTimeout(() => {
                        product.style.opacity = '1';
                        product.style.transform = 'translateY(0)';
                    }, 50);
                    visibleCount++;
                } else {
                    product.style.opacity = '0';
                    product.style.transform = 'translateY(10px)';
                    product.style.display = 'none';
                }
            } else {
                product.style.opacity = '0';
                product.style.transform = 'translateY(10px)';
                product.style.display = 'none';
            }
        });

        if (totalMatching > currentLimit) {
            loadMoreContainer.style.display = 'block';
        } else {
            loadMoreContainer.style.display = 'none';
        }
    }

    filterButtons.forEach(button => {
        button.addEventListener('click', () => {
            filterButtons.forEach(btn => {
                btn.classList.remove('bg-zinc-900', 'text-white', 'ring-2', 'ring-zinc-900', 'ring-offset-2');
                btn.classList.add('bg-zinc-100', 'text-zinc-600', 'hover:bg-zinc-200');
            });
            button.classList.remove('bg-zinc-100', 'text-zinc-600', 'hover:bg-zinc-200');
            button.classList.add('bg-zinc-900', 'text-white', 'ring-2', 'ring-zinc-900', 'ring-offset-2');

            activeFilter = button.innerText.trim();
            currentLimit = 12;
            updateVisibility();
        });
    });

    if (loadMoreBtn) {
        loadMoreBtn.addEventListener('click', () => {
            currentLimit += 12;
            updateVisibility();
        });
    }

    updateVisibility();
});
</script>
"""

import re
content = re.sub(script_pattern, new_script, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Store fixed and updated.")
