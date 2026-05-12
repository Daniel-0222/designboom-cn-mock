/**
 * designboom mock - Main JavaScript
 * Handles: hero slider, mobile menu, search overlay
 */

document.addEventListener('DOMContentLoaded', function() {
    // ============================================
    // HERO SLIDER
    // ============================================
    const slider = document.getElementById('heroSlider');
    if (slider) {
        const slides = slider.querySelectorAll('.hero-slide');
        const prevBtn = slider.querySelector('.slider-prev');
        const nextBtn = slider.querySelector('.slider-next');
        const currentSlideEl = slider.querySelector('.current-slide');
        let currentIndex = 0;
        let autoplayInterval = null;

        function showSlide(index) {
            slides.forEach(function(slide) {
                slide.classList.remove('active');
            });
            currentIndex = (index + slides.length) % slides.length;
            slides[currentIndex].classList.add('active');
            if (currentSlideEl) {
                currentSlideEl.textContent = currentIndex + 1;
            }
        }

        function nextSlide() {
            showSlide(currentIndex + 1);
        }

        function prevSlide() {
            showSlide(currentIndex - 1);
        }

        function startAutoplay() {
            stopAutoplay();
            autoplayInterval = setInterval(nextSlide, 5000);
        }

        function stopAutoplay() {
            if (autoplayInterval) {
                clearInterval(autoplayInterval);
                autoplayInterval = null;
            }
        }

        if (nextBtn) {
            nextBtn.addEventListener('click', function() {
                nextSlide();
                startAutoplay();
            });
        }

        if (prevBtn) {
            prevBtn.addEventListener('click', function() {
                prevSlide();
                startAutoplay();
            });
        }

        // Start autoplay
        if (slides.length > 1) {
            startAutoplay();
        }

        // Pause on hover
        slider.addEventListener('mouseenter', stopAutoplay);
        slider.addEventListener('mouseleave', startAutoplay);
    }

    // ============================================
    // MOBILE MENU
    // ============================================
    const menuToggle = document.getElementById('menuToggle');
    const mainNav = document.getElementById('mainNav');

    if (menuToggle && mainNav) {
        menuToggle.addEventListener('click', function() {
            mainNav.classList.toggle('active');
            menuToggle.classList.toggle('active');
        });
    }

    // ============================================
    // SEARCH OVERLAY
    // ============================================
    const searchToggle = document.getElementById('searchToggle');
    const searchOverlay = document.getElementById('searchOverlay');

    if (searchToggle && searchOverlay) {
        searchToggle.addEventListener('click', function() {
            searchOverlay.classList.toggle('active');
            if (searchOverlay.classList.contains('active')) {
                var input = searchOverlay.querySelector('.search-input');
                if (input) {
                    input.focus();
                }
            }
        });
    }

    // ============================================
    // LAZY IMAGE LOADING (fallback for older browsers)
    // ============================================
    if ('IntersectionObserver' in window) {
        var imageObserver = new IntersectionObserver(function(entries) {
            entries.forEach(function(entry) {
                if (entry.isIntersecting) {
                    var img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                    }
                    imageObserver.unobserve(img);
                }
            });
        });

        document.querySelectorAll('img[data-src]').forEach(function(img) {
            imageObserver.observe(img);
        });
    }
});
