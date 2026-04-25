import re

path = '/Users/beecopter/.gemini/antigravity/scratch/beecopter-replica/sss/index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix CSS path
content = content.replace('/_next/static/chunks/95a972498f5a75ee.css', '/style.css')

# 2. Fix the Init script in FAQ
old_init = '''    // Init
    faqItems.forEach(item => {
        if (item.getAttribute('data-category') === "Genel") {
            item.style.display = 'block';
            item.style.opacity = '1';
        }
    });'''

new_init = '''    // Init
    console.log("Initializing FAQ...");
    faqItems.forEach(item => {
        if (item.getAttribute('data-category') === "Genel") {
            item.style.display = 'block';
            item.style.opacity = '1';
            item.style.transform = 'translateY(0)';
        } else {
            item.style.display = 'none';
        }
    });'''

content = content.replace(old_init, new_init)

# 3. Ensure no opacity:0 remains on main sections
content = re.sub(r'style="opacity:0;transform:translateY\(.*?\)"', '', content)
content = re.sub(r'style="opacity:0;transform:scale\(.*?\)"', '', content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("SSS visibility and CSS path fixed.")
