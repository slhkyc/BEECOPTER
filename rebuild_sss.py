import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/sss/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Dropdown CSS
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
if '</head>' in content:
    content = content.replace('</head>', f'{dropdown_css}\n</head>')

# 2. Add Dropdown HTML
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
if '</nav>' in content:
    content = content.replace('</nav>', f'{dropdown_html}\n</nav>')

# 3. Rebuild FAQ
faq_data = [
    {"cat": "Genel", "q": "BeeCopter hangi hizmetleri sunuyor?", "a": "DJI odaklı üç ana hizmet: prodüksiyon hizmetleri (sinematik ve endüstriyel çekim), DJI özel teknik servis, drone ve aksesuar satışı. Emlak, etkinlik, reklam ve kurumsal projeler için prodüksiyon hizmeti veriyoruz."},
    {"cat": "Genel", "q": "Hangi şehirlerde hizmet veriyorsunuz?", "a": "Merkezimiz Konya'da olmakla birlikte, Türkiye genelinde tüm illere hizmet vermekteyiz. Büyük projeler için ekibimiz lokasyonunuza gelebilir. Teknik servis için ise kargo ile cihaz gönderimi kabul ediyoruz."},
    {"cat": "Genel", "q": "Lisanslı pilot kullanıyor musunuz?", "a": "Evet, tüm pilotlarımız Sivil Havacılık Genel Müdürlüğü (SHGM) onaylı İHA0, İHA1 ve İHA2 sertifikalarına sahiptir. Tüm uçuşlarımız yasal izinler çerçevesinde gerçekleştirilmektedir."},
    {"cat": "Prodüksiyon", "q": "Prodüksiyon hizmeti fiyatları nasıl belirleniyor?", "a": "Fiyatlarımız projenin kapsamına, çekim süresine, lokasyona ve özel gereksinimlere göre belirleniyor. Ücretsiz keşif ve detaylı fiyat teklifi için bizimle iletişime geçebilirsiniz."},
    {"cat": "Prodüksiyon", "q": "Hangi çözünürlüklerde çekim yapabiliyorsunuz?", "a": "4K ve 8K çözünürlükte video, 48MP ve üzeri fotoğraf çekimi yapabiliyoruz. Ayrıca termal kamera, gece görüş ve 360 derece panoramik çekim gibi özel seçeneklerimiz de mevcut."},
    {"cat": "Prodüksiyon", "q": "Kötü hava koşullarında çekim yapılabiliyor mu?", "a": "Güvenlik önceliğimizdir. Şiddetli rüzgar, yağış veya sis gibi olumsuz hava koşullarında çekim yapılamaz. Ancak ekipmanlarımız hafif yağışa dayanıklı modelleri de kapsamaktadır. Kararı pilotumuz güvenlik risklerini değerlendirerek verir."},
    {"cat": "Prodüksiyon", "q": "Çekim sonrası kurgu/edit hizmeti veriyor musunuz?", "a": "Evet, çekilen ham görüntülerin kurgulanması, renk düzenlemesi (grading), müzik eklenmesi ve grafik tasarım süreçlerini kapsayan tam paket hizmet sunuyoruz."},
    {"cat": "Teknik Servis", "q": "Hangi marka ve modellere servis veriyorsunuz?", "a": "Sadece DJI marka drone modelleri için profesyonel özel teknik servis hizmeti sunuyoruz."},
    {"cat": "Teknik Servis", "q": "Servis süresi ne kadar?", "a": "Çoğu onarım 3-5 iş günü içinde tamamlanır. Parça siparişi gerektiren durumlarda bu süre uzayabilir. Cihazınızın durumu hakkında süreç boyunca bilgilendirilirsiniz."},
    {"cat": "Teknik Servis", "q": "Cihazımı nasıl gönderebilirim?", "a": "Cihazınızı Konya merkezli teknik servisimize elden teslim edebilir veya anlaşmalı olduğumuz kargo firmaları aracılığıyla Türkiye'nin her yerinden gönderebilirsiniz. Kargo detayları için lütfen bizimle iletişime geçin."},
    {"cat": "Store", "q": "Satışta hangi markalar var?", "a": "Mağazamızda DJI marka drone, gimbal, aksiyon kamerası ve 360 kameraların tedariğini sağlamaktayız."},
    {"cat": "Store", "q": "Taksitli ödeme seçeneği var mı?", "a": "Evet, anlaşmalı bankalar aracılığıyla 3 taksit seçeneği sunuyoruz. Güncel kampanyalar için mağazamızı ziyaret edebilir veya bizimle iletişime geçebilirsiniz."},
    {"cat": "Store", "q": "Ürün iade ve değişim politikanız nedir?", "a": "Orijinal ambalajı açılmamış, kullanılmamış ve yeniden satışa uygun ürünler için 14 gün içinde iade veya değişim imkanı sunuyoruz. Aktivasyonu yapılmış drone modelleri iade kapsamı dışındadır."}
]

faq_html_items = []
for item in faq_data:
    faq_html_items.append(f'''
<div class="faq-item overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-md" data-category="{item["cat"]}" style="display: none; opacity: 0; transform: translateY(10px); transition: all 0.3s ease-out;">
    <button type="button" class="faq-trigger flex w-full min-h-[44px] items-center justify-between gap-4 p-5 text-left sm:p-6">
        <h3 class="font-heading text-lg font-semibold text-black">{item["q"]}</h3>
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-chevron-down h-5 w-5 shrink-0 text-zinc-400 transition-transform duration-200" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg>
    </button>
    <div class="faq-answer" style="max-height: 0; opacity: 0; overflow: hidden; transition: all 0.3s ease-out;">
        <div class="border-t border-zinc-100 px-6 pb-6 pt-4">
            <p class="font-body text-base leading-relaxed text-zinc-600">{item["a"]}</p>
        </div>
    </div>
</div>''')

faq_html = "\n".join(faq_html_items)

# 4. Inject FAQ and Filters
# Replace the whole section content to avoid duplicates
section_pattern = re.compile(r'<section class="py-12 sm:py-16 lg:py-24">.*?</section>', re.DOTALL)
new_section = f'''
<section class="py-12 sm:py-16 lg:py-24">
    <div class="mx-auto max-w-4xl px-4 sm:px-6">
        <div class="mb-10 flex justify-center overflow-x-auto pb-2 [-webkit-overflow-scrolling:touch] sm:mb-12 sm:flex-wrap sm:overflow-visible sm:pb-0">
            <div class="flex min-w-0 gap-2 sm:flex-wrap sm:justify-center" id="faq-filters">
                <button type="button" data-filter="Genel" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-900 text-white">Genel</button>
                <button type="button" data-filter="Prodüksiyon" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Prodüksiyon</button>
                <button type="button" data-filter="Teknik Servis" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Teknik Servis</button>
                <button type="button" data-filter="Store" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Store</button>
            </div>
        </div>
        <div id="faq-container" class="space-y-4">
            {faq_html}
        </div>
    </div>
</section>
'''
content = section_pattern.sub(new_section, content)

# 5. Add Script
script = '''
<script>
document.addEventListener('DOMContentLoaded', () => {
    // Dropdown Logic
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

    // FAQ Logic
    const triggers = document.querySelectorAll('.faq-trigger');
    const faqItems = document.querySelectorAll('.faq-item');
    const filterBtns = document.querySelectorAll('.faq-filter-btn');

    triggers.forEach(trigger => {
        trigger.addEventListener('click', () => {
            const item = trigger.parentElement;
            const answer = item.querySelector('.faq-answer');
            const icon = trigger.querySelector('svg');
            const isOpen = answer.style.maxHeight !== '0px' && answer.style.maxHeight !== '';

            document.querySelectorAll('.faq-answer').forEach(el => {
                el.style.maxHeight = '0px';
                el.style.opacity = '0';
                el.parentElement.querySelector('svg').style.transform = 'rotate(0deg)';
            });

            if (!isOpen) {
                answer.style.maxHeight = answer.scrollHeight + 'px';
                answer.style.opacity = '1';
                icon.style.transform = 'rotate(180deg)';
            }
        });
    });

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const filter = btn.getAttribute('data-filter');
            filterBtns.forEach(b => {
                b.classList.remove('bg-zinc-900', 'text-white');
                b.classList.add('bg-zinc-100', 'text-zinc-600');
            });
            btn.classList.remove('bg-zinc-100', 'text-zinc-600');
            btn.classList.add('bg-zinc-900', 'text-white');

            faqItems.forEach(item => {
                if (item.getAttribute('data-category') === filter) {
                    item.style.display = 'block';
                    setTimeout(() => item.style.opacity = '1', 10);
                } else {
                    item.style.opacity = '0';
                    item.style.display = 'none';
                }
            });
        });
    });

    // Init
    faqItems.forEach(item => {
        if (item.getAttribute('data-category') === "Genel") {
            item.style.display = 'block';
            item.style.opacity = '1';
        }
    });
});
</script>
'''
if '</body>' in content:
    content = content.replace('</body>', f'{script}\n</body>')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("SSS rebuilt and dropdown fixed.")
