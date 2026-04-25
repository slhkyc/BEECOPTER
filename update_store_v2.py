import os
import shutil
import re

source_dir = '/Users/beecopter/Desktop/STORE'
dest_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/assets/store'
html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/store/index.html'

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

# 1. Process files and categorize
products_html = []
files = os.listdir(source_dir)
files.sort()

for filename in files:
    if filename.startswith('.'):
        continue
    
    source_path = os.path.join(source_dir, filename)
    clean_filename = filename.replace(' ', '_').replace('İ', 'i').replace('i̇', 'i')
    dest_path = os.path.join(dest_dir, clean_filename)
    shutil.copy2(source_path, dest_path)
    
    name_without_ext = filename
    for ext in ['.jpg', '.jpeg', '.png', '.webp', '.avif']:
        name_without_ext = name_without_ext.replace(ext, '')
    
    formatted_name = name_without_ext.replace('İ', 'i').lower()
    if formatted_name:
        formatted_name = formatted_name[0].upper() + formatted_name[1:]
    
    # Improved Categorization
    cat = "aksesuar" # Default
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

    # Added 'hidden-product' class for pagination
    product_html = f"""
<div class="product-item hidden-product" data-category="{cat}" style="display: none; opacity: 0; transform: translateY(10px); transition: all 0.3s ease;">
    <div class="group block overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-lg">
        <div class="relative aspect-[4/3] overflow-hidden bg-zinc-100 flex items-center justify-center p-4">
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

# 2. Update HTML with new filter buttons and grid
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Filter Buttons
filter_area_pattern = re.compile(r'<div class="flex items-center gap-2 overflow-x-auto pb-4 scrollbar-hide">.*?</div>', re.DOTALL)
new_filters = """<div class="flex items-center gap-2 overflow-x-auto pb-4 scrollbar-hide">
    <button class="whitespace-nowrap rounded-full bg-zinc-900 px-6 py-2.5 text-sm font-semibold text-white ring-2 ring-zinc-900 ring-offset-2 transition-all">Tümü</button>
    <button class="whitespace-nowrap rounded-full bg-zinc-100 px-6 py-2.5 text-sm font-semibold text-zinc-600 transition-all hover:bg-zinc-200">Drone</button>
    <button class="whitespace-nowrap rounded-full bg-zinc-100 px-6 py-2.5 text-sm font-semibold text-zinc-600 transition-all hover:bg-zinc-200">Kamera</button>
    <button class="whitespace-nowrap rounded-full bg-zinc-100 px-6 py-2.5 text-sm font-semibold text-zinc-600 transition-all hover:bg-zinc-200">Gimbal</button>
    <button class="whitespace-nowrap rounded-full bg-zinc-100 px-6 py-2.5 text-sm font-semibold text-zinc-600 transition-all hover:bg-zinc-200">Aksesuar</button>
    <button class="whitespace-nowrap rounded-full bg-zinc-100 px-6 py-2.5 text-sm font-semibold text-zinc-600 transition-all hover:bg-zinc-200">İkinci El</button>
</div>"""
content = filter_area_pattern.sub(new_filters, content)

# Replace Grid Content
grid_pattern = re.compile(r'(<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:gap-6 lg:grid-cols-3">).*?(</div>\s*<div class="mt-12 text-center">)', re.DOTALL)
content = grid_pattern.sub(r'\1\n' + products_html_str + r'\n\2', content)

# Update "Load More" Button
load_more_area = '<div class="mt-12 text-center"><button class="inline-flex items-center gap-2 rounded-full border border-zinc-200 bg-white px-8 py-3 text-sm font-bold text-black transition-all hover:border-black hover:shadow-lg">Daha fazla ürün yükle<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus h-4 w-4"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg></button></div>'
# We need to give it an ID for the script
new_load_more = '<div class="mt-12 text-center" id="load-more-container"><button id="load-more-btn" class="inline-flex items-center gap-2 rounded-full border border-zinc-200 bg-white px-8 py-3 text-sm font-bold text-black transition-all hover:border-black hover:shadow-lg">Daha fazla ürün yükle<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus h-4 w-4"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg></button></div>'
content = content.replace(load_more_area, new_load_more)

# 3. Add Updated Script
filter_script = """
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
            const label = product.querySelector('p').innerText;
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
            currentLimit = 12; // Reset limit on filter change
            updateVisibility();
        });
    });

    loadMoreBtn.addEventListener('click', () => {
        currentLimit += 12;
        updateVisibility();
    });

    updateVisibility();
});
</script>
"""

# Remove old script if exists and add new one
content = re.sub(r'<script>.*?document\.querySelectorAll\(\'\.scrollbar-hide button\'\).*?</script>', '', content, flags=re.DOTALL)
content = content.replace('</body>', f'{filter_script}\n</body>')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Updated store with {len(products_html)} products, new categories, and load more logic.")
