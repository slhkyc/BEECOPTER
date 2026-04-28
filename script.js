document.addEventListener('DOMContentLoaded', () => {
    // Select all elements that have inline styles hiding them
    const animatedElements = document.querySelectorAll('[style*="opacity:0"], [style*="opacity: 0"]');
    
    // Smoothly reveal elements by transitioning their opacity and transform
    animatedElements.forEach((el, index) => {
        el.style.transition = 'opacity 0.8s ease-out, transform 0.8s ease-out';
        
        // Use a staggered timeout for a nice waterfall effect
        setTimeout(() => {
            el.style.opacity = '1';
            el.style.transform = 'translate(0px, 0px)';
        }, 100 + (index * 50)); // stagger the appearance
    });

    // Mobile menu toggle logic
    const menuButton = document.querySelector('button[aria-label="Menüyü aç"]');
    const mobileMenu = document.getElementById('mobile-menu');
    const closeButton = document.getElementById('mobile-menu-close');
    const backdrop = document.getElementById('mobile-menu-backdrop');

    if (menuButton && mobileMenu) {
        const toggleMenu = (show) => {
            if (show) {
                mobileMenu.classList.add('active');
                document.body.style.overflow = 'hidden';
            } else {
                mobileMenu.classList.remove('active');
                document.body.style.overflow = '';
            }
        };

        menuButton.addEventListener('click', () => toggleMenu(true));
        if (closeButton) closeButton.addEventListener('click', () => toggleMenu(false));
        if (backdrop) backdrop.addEventListener('click', () => toggleMenu(false));
        
        // Close menu when clicking on a link
        const mobileLinks = mobileMenu.querySelectorAll('a');
        mobileLinks.forEach(link => {
            link.addEventListener('click', () => toggleMenu(false));
        });
    }

    // Handle any Marquee animations (Tailwind provides the animation class, but we may need to duplicate the list if it is not duplicated in HTML)
    const marqueeTrack = document.querySelector('.logo-marquee-track');
    if (marqueeTrack) {
        // Simple manual marquee if the CSS animation doesn't work out of the box
        // But usually Tailwind has animate-marquee, the original CSS will handle it.
        // We'll leave it to CSS.
    }

    // Kurumsal Dropdown logic
    const kurumsalButton = document.querySelector('button[aria-haspopup="true"]');
    const dropdownMenu = document.getElementById('kurumsal-dropdown');

    if (kurumsalButton && dropdownMenu) {
        let isDropdownOpen = false;

        const toggleDropdown = () => {
            isDropdownOpen = !isDropdownOpen;
            kurumsalButton.setAttribute('aria-expanded', isDropdownOpen);
            
            const chevron = kurumsalButton.querySelector('svg');
            if (chevron) {
                chevron.style.transform = isDropdownOpen ? 'rotate(180deg)' : 'rotate(0deg)';
            }

            if (isDropdownOpen) {
                dropdownMenu.classList.remove('hidden-dropdown');
                dropdownMenu.classList.add('visible-dropdown');
            } else {
                dropdownMenu.classList.remove('visible-dropdown');
                dropdownMenu.classList.add('hidden-dropdown');
            }
        };

        kurumsalButton.addEventListener('click', (e) => {
            e.stopPropagation();
            toggleDropdown();
        });

        // Close when clicking outside
        document.addEventListener('click', (e) => {
            if (isDropdownOpen && !dropdownMenu.contains(e.target) && !kurumsalButton.contains(e.target)) {
                toggleDropdown();
            }
        });
    }

    // Theme toggle logic
    const themeToggleBtn = document.getElementById('theme-toggle');
    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const isDark = document.documentElement.classList.toggle('dark');
            localStorage.setItem('theme', isDark ? 'dark' : 'light');
        });
    }
});
