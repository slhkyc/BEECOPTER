import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/sss/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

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

# 1. Rebuild FAQ HTML
faq_html_items = []
for i, item in enumerate(faq_data):
    # We'll hide all by default except maybe none
    faq_html_items.append(f'''
<div class="faq-item overflow-hidden rounded-2xl border border-zinc-200 bg-white transition-shadow hover:shadow-md" data-category="{item["cat"]}">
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

# 2. Replace question list in HTML
# Find the container: <div class="space-y-4"><div class="space-y-4" style="opacity:0;transform:translateY(10px)">...</div></div>
pattern = re.compile(r'<div class="space-y-4"><div class="space-y-4".*?>(.*?)</div></div>', re.DOTALL)
content = pattern.sub(f'<div class="space-y-4"><div id="faq-container" class="space-y-4" style="opacity:1;transform:none">{faq_html}</div></div>', content)

# 3. Fix filter buttons
filter_buttons_pattern = re.compile(r'<div class="flex min-w-0 gap-2 sm:flex-wrap sm:justify-center">.*?</div>', re.DOTALL)
new_filters = '''<div class="flex min-w-0 gap-2 sm:flex-wrap sm:justify-center" id="faq-filters">
    <button type="button" data-filter="Genel" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-900 text-white">Genel</button>
    <button type="button" data-filter="Prodüksiyon" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Prodüksiyon</button>
    <button type="button" data-filter="Teknik Servis" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Teknik Servis</button>
    <button type="button" data-filter="Store" class="faq-filter-btn min-h-[44px] shrink-0 rounded-full px-5 py-2.5 text-sm font-medium transition-all sm:min-h-0 bg-zinc-100 text-zinc-600 hover:bg-zinc-200">Store</button>
</div>'''
content = filter_buttons_pattern.sub(new_filters, content)

# 4. Add Script
script = '''
<script>
document.addEventListener('DOMContentLoaded', () => {
    // 1. Accordion Logic
    const triggers = document.querySelectorAll('.faq-trigger');
    
    triggers.forEach(trigger => {
        trigger.addEventListener('click', () => {
            const item = trigger.parentElement;
            const answer = item.querySelector('.faq-answer');
            const icon = trigger.querySelector('svg');
            const isOpen = answer.style.maxHeight !== '0px' && answer.style.maxHeight !== '';

            // Close others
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

    // 2. Filter Logic
    const filterBtns = document.querySelectorAll('.faq-filter-btn');
    const faqItems = document.querySelectorAll('.faq-item');

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const filter = btn.getAttribute('data-filter');
            
            // Update active btn style
            filterBtns.forEach(b => {
                b.classList.remove('bg-zinc-900', 'text-white');
                b.classList.add('bg-zinc-100', 'text-zinc-600');
            });
            btn.classList.remove('bg-zinc-100', 'text-zinc-600');
            btn.classList.add('bg-zinc-900', 'text-white');

            // Filter items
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

    // Initialize: Show only 'Genel'
    const initialFilter = "Genel";
    faqItems.forEach(item => {
        if (item.getAttribute('data-category') === initialFilter) {
            item.style.display = 'block';
            item.style.opacity = '1';
        } else {
            item.style.display = 'none';
            item.style.opacity = '0';
        }
    });
});
</script>
'''

if 'const triggers = document.querySelectorAll' not in content:
    content = content.replace('</body>', f'{script}\n</body>')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("SSS section patched with all 13 questions and interactivity.")
