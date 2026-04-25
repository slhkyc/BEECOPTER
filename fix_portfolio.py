import re

html_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/yapilan-isler/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# The exact injected block
injected_block = '''<div id="posters-container" style="display: none;">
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
</div>'''

# Revert the corrupted replace
corrupted_str = '</div></div>\n' + injected_block + '\n</div></section>'
content = content.replace(corrupted_str, '</div></div></section>')

# Now inject it only exactly where it needs to be!
# It needs to be inside <div id="panel-portfolio">...</div>
# Let's find the end of the videos grid
# Specifically, we wrapped the videos in <div id="videos-container">
# So the end of videos-container is right before:
# <div class="mt-10 flex justify-center sm:mt-12"><button type="button" class="mobile-tap-target rounded-full ...">Daha fazla video göster (<!-- -->6<!-- --> daha)</button></div>
# Actually wait, videos-container should contain the grid and the button.
# Let's find: <button type="button" class="mobile-tap-target rounded-full border border-zinc-300 bg-white px-6 py-3 text-sm font-semibold text-zinc-800 shadow-sm transition-all hover:border-[#F39C12]/50 hover:bg-zinc-50">Daha fazla video göster (<!-- -->6<!-- --> daha)</button></div></div>
target_marker = '</div></div></div></section>' # this is the end of the panel-portfolio section

# Actually, the original string before my mistake was:
# <div class="mt-10 flex justify-center sm:mt-12"><button type="button" class="mobile-tap-target rounded-full border border-zinc-300 bg-white px-6 py-3 text-sm font-semibold text-zinc-800 shadow-sm transition-all hover:border-[#F39C12]/50 hover:bg-zinc-50">Daha fazla video göster (<!-- -->6<!-- --> daha)</button></div></div></div></section>
# But wait, my previous script added `<div id="videos-container">` at the start of `panel-portfolio`.
# So `panel-portfolio` now has an unclosed `videos-container` div!
# I need to close it before adding the `posters-container`.

# Let's do this robustly using regex.
# Find where <div id="videos-container"> is.
if '<div id="videos-container">' in content:
    # Find the button div that ends the videos section
    button_html = '<div class="mt-10 flex justify-center sm:mt-12"><button type="button" class="mobile-tap-target rounded-full border border-zinc-300 bg-white px-6 py-3 text-sm font-semibold text-zinc-800 shadow-sm transition-all hover:border-[#F39C12]/50 hover:bg-zinc-50">Daha fazla video göster (<!-- -->6<!-- --> daha)</button></div>'
    
    if button_html in content:
        # Close videos-container, then add posters-container
        content = content.replace(
            button_html + '</div>', # the extra </div> closes panel-portfolio
            button_html + '</div>\n' + injected_block + '\n</div>'
        )

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Portfolio page fixed successfully.")
