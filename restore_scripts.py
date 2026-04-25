import os

dropdown_script = '''
<script>
document.addEventListener('DOMContentLoaded', () => {
    // Dropdown logic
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

faq_script = '''
<script>
document.addEventListener('DOMContentLoaded', () => {
    const faqItems = document.querySelectorAll('.faq-item');
    const filterButtons = document.querySelectorAll('.faq-filter-btn');

    // Init
    faqItems.forEach(item => {
        if (item.getAttribute('data-category') === "Genel") {
            item.style.display = 'block';
            item.style.opacity = '1';
            item.style.transform = 'translateY(0)';
        } else {
            item.style.display = 'none';
        }
    });

    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const filter = btn.getAttribute('data-filter');
            
            filterButtons.forEach(b => {
                b.classList.remove('bg-zinc-900', 'text-white');
                b.classList.add('bg-zinc-100', 'text-zinc-600');
            });
            btn.classList.remove('bg-zinc-100', 'text-zinc-600');
            btn.classList.add('bg-zinc-900', 'text-white');

            faqItems.forEach(item => {
                if (item.getAttribute('data-category') === filter) {
                    item.style.display = 'block';
                    setTimeout(() => {
                        item.style.opacity = '1';
                        item.style.transform = 'translateY(0)';
                    }, 10);
                } else {
                    item.style.display = 'none';
                    item.style.opacity = '0';
                    item.style.transform = 'translateY(10px)';
                }
            });
        });
    });

    const triggers = document.querySelectorAll('.faq-trigger');
    triggers.forEach(trigger => {
        trigger.addEventListener('click', () => {
            const item = trigger.closest('.faq-item');
            const answer = item.querySelector('.faq-answer');
            const icon = trigger.querySelector('svg');
            const isOpen = answer.style.maxHeight !== '0px' && answer.style.maxHeight !== '';

            document.querySelectorAll('.faq-answer').forEach(ans => {
                ans.style.maxHeight = '0px';
                ans.style.opacity = '0';
            });
            document.querySelectorAll('.faq-trigger svg').forEach(svg => svg.style.transform = 'rotate(0deg)');

            if (!isOpen) {
                answer.style.maxHeight = '500px';
                answer.style.opacity = '1';
                icon.style.transform = 'rotate(180deg)';
            }
        });
    });
});
</script>
'''

# Apply to SSS
sss_path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/sss/index.html'
with open(sss_path, 'r') as f: content = f.read()
if '</script>' not in content:
    content = content.replace('</body>', f'{dropdown_script}\n{faq_script}\n</body>')
with open(sss_path, 'w') as f: f.write(content)

# Apply to all others (just dropdown)
root_dir = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica'
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html') and 'sss/index.html' not in os.path.join(root, file):
            path = os.path.join(root, file)
            with open(path, 'r') as f: content = f.read()
            if '</script>' not in content:
                content = content.replace('</body>', f'{dropdown_script}\n</body>')
            with open(path, 'w') as f: f.write(content)

print("Essential scripts restored.")
