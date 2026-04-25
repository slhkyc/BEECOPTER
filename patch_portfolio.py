import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/yapilan-isler/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Wrap the existing video content in a <div id="videos-container">
start_marker = '<div id="panel-portfolio" role="tabpanel" aria-labelledby="tab-videos" class="min-h-[240px]">'
if start_marker in content and 'id="videos-container"' not in content:
    content = content.replace(
        start_marker,
        start_marker + '\n<div id="videos-container">'
    )
    
    # Close the videos-container before the end of the section
    end_marker = '</section>'
    # Actually, panel-portfolio ends right before </section>
    # Let's find the closing div of panel-portfolio
    # panel-portfolio is closed by </div></div></section>
    content = content.replace(
        '</div></div></section>',
        '</div></div>\n' + 
        # Insert Posters HTML here
        '''<div id="posters-container" style="display: none;">
    <div class="mb-10 flex flex-col gap-3 sm:mb-14 sm:flex-row sm:items-end sm:justify-between" style="opacity:1;transform:translateY(0px)">
        <div>
            <div class="mb-2 inline-flex items-center gap-2 rounded-full bg-zinc-100 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-zinc-600">
                <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-film h-3.5 w-3.5 text-zinc-500" aria-hidden="true"><rect width="18" height="18" x="3" y="3" rx="2"></rect><path d="M7 3v18"></path><path d="M3 7.5h4"></path><path d="M3 12h18"></path><path d="M3 16.5h4"></path><path d="M17 3v18"></path><path d="M17 7.5h4"></path><path d="M17 16.5h4"></path></svg>
                Afişler
            </div>
            <h2 class="font-heading-serif text-3xl font-bold tracking-tight text-zinc-900 sm:text-4xl">Film afişleri</h2>
            <p class="font-body mt-2 max-w-xl text-sm text-zinc-600">Projelerimizde imza attığımız sinema filmi afişleri.</p>
        </div>
    </div>
    <div class="grid gap-8 lg:grid-cols-3 lg:gap-10">
        <article class="flex flex-col rounded-3xl border border-zinc-200/90 bg-zinc-50/80 p-4 shadow-sm sm:p-5">
            <div class="relative aspect-[2/3] w-full overflow-hidden rounded-2xl bg-zinc-900 shadow-lg ring-1 ring-zinc-200/80">
                <img src="/assets/rumi-1684623714.jpg" class="object-cover w-full h-full" alt="Rumi">
            </div>
        </article>
        <article class="flex flex-col rounded-3xl border border-zinc-200/90 bg-zinc-50/80 p-4 shadow-sm sm:p-5">
            <div class="relative aspect-[2/3] w-full overflow-hidden rounded-2xl bg-zinc-900 shadow-lg ring-1 ring-zinc-200/80">
                <img src="/assets/malazgirt-1071-sinema.jpg" class="object-cover w-full h-full" alt="Malazgirt 1071">
            </div>
        </article>
        <article class="flex flex-col rounded-3xl border border-zinc-200/90 bg-zinc-50/80 p-4 shadow-sm sm:p-5">
            <div class="relative aspect-[2/3] w-full overflow-hidden rounded-2xl bg-zinc-900 shadow-lg ring-1 ring-zinc-200/80">
                <img src="/assets/20220512-kurak-gunler-arda-aktas-906x1024.jpg" class="object-cover w-full h-full" alt="Kurak Günler">
            </div>
        </article>
        <article class="flex flex-col rounded-3xl border border-zinc-200/90 bg-zinc-50/80 p-4 shadow-sm sm:p-5">
            <div class="relative aspect-[2/3] w-full overflow-hidden rounded-2xl bg-zinc-900 shadow-lg ring-1 ring-zinc-200/80">
                <img src="/assets/images.webp" class="object-cover w-full h-full" alt="Afiş">
            </div>
        </article>
        <article class="flex flex-col rounded-3xl border border-zinc-200/90 bg-zinc-50/80 p-4 shadow-sm sm:p-5">
            <div class="relative aspect-[2/3] w-full overflow-hidden rounded-2xl bg-zinc-900 shadow-lg ring-1 ring-zinc-200/80">
                <img src="/assets/cec446da7d3590ff2cca71b42b28527b.webp" class="object-cover w-full h-full" alt="Afiş">
            </div>
        </article>
    </div>
</div>
</div></section>'''
    )

# 2. Add Tab Toggle JS Logic
js_logic = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    const tabVideos = document.getElementById('tab-videos');
    const tabPosters = document.getElementById('tab-posters');
    const videosContainer = document.getElementById('videos-container');
    const postersContainer = document.getElementById('posters-container');
    
    if (tabVideos && tabPosters && videosContainer && postersContainer) {
        tabVideos.addEventListener('click', () => {
            // Update buttons
            tabVideos.setAttribute('aria-selected', 'true');
            tabVideos.className = 'mobile-tap-target flex flex-1 items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-all duration-200 sm:flex-initial sm:px-5 bg-white text-zinc-900 shadow-md ring-1 ring-zinc-200/80';
            tabVideos.querySelector('svg').classList.remove('text-zinc-500');
            tabVideos.querySelector('svg').classList.add('text-[#d35400]');
            
            tabPosters.setAttribute('aria-selected', 'false');
            tabPosters.className = 'mobile-tap-target flex flex-1 items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-all duration-200 sm:flex-initial sm:px-5 text-zinc-600 hover:text-zinc-900';
            tabPosters.querySelector('svg').classList.remove('text-[#d35400]');
            tabPosters.querySelector('svg').classList.add('text-zinc-500');
            
            // Show/Hide content
            videosContainer.style.display = 'block';
            postersContainer.style.display = 'none';
        });

        tabPosters.addEventListener('click', () => {
            // Update buttons
            tabPosters.setAttribute('aria-selected', 'true');
            tabPosters.className = 'mobile-tap-target flex flex-1 items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-all duration-200 sm:flex-initial sm:px-5 bg-white text-zinc-900 shadow-md ring-1 ring-zinc-200/80';
            tabPosters.querySelector('svg').classList.remove('text-zinc-500');
            tabPosters.querySelector('svg').classList.add('text-[#d35400]');
            
            tabVideos.setAttribute('aria-selected', 'false');
            tabVideos.className = 'mobile-tap-target flex flex-1 items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-all duration-200 sm:flex-initial sm:px-5 text-zinc-600 hover:text-zinc-900';
            tabVideos.querySelector('svg').classList.remove('text-[#d35400]');
            tabVideos.querySelector('svg').classList.add('text-zinc-500');
            
            // Show/Hide content
            videosContainer.style.display = 'none';
            postersContainer.style.display = 'block';
        });
    }
});
</script>
"""

if 'const tabVideos = document.getElementById' not in content:
    content = content.replace('</body>', f'{js_logic}\n</body>')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Portfolio page patched successfully.")
