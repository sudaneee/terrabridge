/* ============================================================
   TERRABRIDGE — MAIN JAVASCRIPT
   ============================================================ */

'use strict';

document.addEventListener('DOMContentLoaded', function () {

    // ---- Preloader ----
    const preloader = document.getElementById('preloader');
    if (preloader) {
        window.addEventListener('load', function () {
            setTimeout(() => preloader.classList.add('hidden'), 400);
        });
        setTimeout(() => preloader.classList.add('hidden'), 3000);
    }

    // ---- Navbar Scroll Effect ----
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        const handleScroll = () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        };
        window.addEventListener('scroll', handleScroll, { passive: true });
        handleScroll();
    }

    // ---- AOS Init ----
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 700,
            easing: 'ease-out-cubic',
            once: true,
            offset: 80,
        });
    }

    // ---- Back to Top ----
    const backToTop = document.getElementById('backToTop');
    if (backToTop) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 400) {
                backToTop.classList.add('visible');
            } else {
                backToTop.classList.remove('visible');
            }
        }, { passive: true });

        backToTop.addEventListener('click', function () {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ---- Auto-dismiss messages ----
    const alerts = document.querySelectorAll('.messages-container .alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // ---- Dashboard Sidebar Mobile Toggle ----
    const sidebarToggle = document.getElementById('sidebarToggle');
    const dashboardSidebar = document.querySelector('.dashboard-sidebar');
    if (sidebarToggle && dashboardSidebar) {
        sidebarToggle.addEventListener('click', function () {
            dashboardSidebar.classList.toggle('open');
        });

        // Close on outside click
        document.addEventListener('click', function (e) {
            if (!dashboardSidebar.contains(e.target) && !sidebarToggle.contains(e.target)) {
                dashboardSidebar.classList.remove('open');
            }
        });
    }

    // ---- Active nav link ----
    const currentPath = window.location.pathname;
    document.querySelectorAll('.sidebar-nav-link').forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // ---- Smooth anchor links ----
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href === '#' || href === '#!') return;
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ---- Partners Marquee (duplicate for infinite loop) ----
    const marquee = document.querySelector('.partners-marquee');
    if (marquee) {
        const clone = marquee.innerHTML;
        marquee.innerHTML = clone + clone;
    }

    // ---- HTMX event handlers ----
    document.body.addEventListener('htmx:afterSwap', function (e) {
        if (typeof AOS !== 'undefined') AOS.refresh();
    });

    // ---- Form enhancement ----
    document.querySelectorAll('input[type="file"]').forEach(input => {
        const label = input.nextElementSibling;
        input.addEventListener('change', function () {
            if (this.files && this.files[0] && label) {
                label.textContent = this.files[0].name;
            }
        });
    });

    // ---- Tooltip initialization ----
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(el => new bootstrap.Tooltip(el));

    // ---- Gallery Lightbox (simple) ----
    document.querySelectorAll('.gallery-item img').forEach(img => {
        img.style.cursor = 'pointer';
        img.addEventListener('click', function () {
            const modal = document.createElement('div');
            modal.className = 'gallery-modal';
            modal.innerHTML = `
                <div class="gallery-modal-overlay" onclick="this.parentElement.remove()">
                    <div class="gallery-modal-content">
                        <img src="${this.src}" alt="${this.alt}">
                        <button onclick="this.closest('.gallery-modal').remove()" class="gallery-modal-close">
                            <i class="bi bi-x-lg"></i>
                        </button>
                    </div>
                </div>`;
            document.body.appendChild(modal);
        });
    });

    // ---- Copy to clipboard ----
    document.querySelectorAll('[data-copy]').forEach(btn => {
        btn.addEventListener('click', function () {
            const text = this.dataset.copy;
            navigator.clipboard.writeText(text).then(() => {
                const original = this.innerHTML;
                this.innerHTML = '<i class="bi bi-check2"></i> Copied!';
                setTimeout(() => this.innerHTML = original, 2000);
            });
        });
    });

    // ---- Application form progress ----
    updateFormProgress();

    function updateFormProgress() {
        const form = document.querySelector('form.application-form');
        if (!form) return;
        const fields = form.querySelectorAll('input, textarea, select');
        let filled = 0;
        fields.forEach(field => {
            if (field.value.trim()) filled++;
        });
        const progress = Math.round((filled / fields.length) * 100);
        const bar = document.querySelector('.form-progress-bar');
        if (bar) {
            bar.style.width = progress + '%';
            bar.textContent = progress + '%';
        }
    }

    // ---- Confirmation dialogs ----
    document.querySelectorAll('[data-confirm]').forEach(el => {
        el.addEventListener('click', function (e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
                return false;
            }
        });
    });

    // ---- Charts (if chart elements exist) ----
    initCharts();

    function initCharts() {
        // Application Status Chart
        const appChartEl = document.getElementById('applicationStatusChart');
        if (appChartEl && typeof Chart !== 'undefined') {
            const data = JSON.parse(appChartEl.dataset.stats || '[]');
            new Chart(appChartEl, {
                type: 'doughnut',
                data: {
                    labels: data.map(d => d.status),
                    datasets: [{
                        data: data.map(d => d.count),
                        backgroundColor: ['#0B6E4F', '#D4A017', '#1F2937', '#3b82f6', '#ef4444', '#8b5cf6', '#06b6d4', '#f59e0b'],
                        borderWidth: 0,
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: 'bottom' }
                    },
                    cutout: '65%',
                }
            });
        }

        // User Roles Chart
        const userChartEl = document.getElementById('userRolesChart');
        if (userChartEl && typeof Chart !== 'undefined') {
            const data = JSON.parse(userChartEl.dataset.stats || '[]');
            new Chart(userChartEl, {
                type: 'bar',
                data: {
                    labels: data.map(d => d.role),
                    datasets: [{
                        label: 'Users',
                        data: data.map(d => d.count),
                        backgroundColor: 'rgba(11,110,79,0.8)',
                        borderRadius: 6,
                    }]
                },
                options: {
                    responsive: true,
                    plugins: { legend: { display: false } },
                    scales: {
                        y: { beginAtZero: true, grid: { color: 'rgba(0,0,0,0.05)' } },
                        x: { grid: { display: false } },
                    }
                }
            });
        }
    }

});

// ---- Gallery Modal CSS (injected) ----
const galleryModalStyle = document.createElement('style');
galleryModalStyle.textContent = `
.gallery-modal { position: fixed; inset: 0; z-index: 9999; }
.gallery-modal-overlay {
    position: absolute; inset: 0;
    background: rgba(0,0,0,0.95);
    display: flex; align-items: center; justify-content: center;
    padding: 2rem;
}
.gallery-modal-content { position: relative; max-width: 90vw; max-height: 90vh; }
.gallery-modal-content img { max-width: 100%; max-height: 85vh; border-radius: 12px; }
.gallery-modal-close {
    position: absolute; top: -16px; right: -16px;
    width: 36px; height: 36px; border-radius: 50%;
    background: var(--color-accent, #D4A017); color: #fff; border: none;
    display: flex; align-items: center; justify-content: center;
    cursor: pointer; font-size: 0.9rem; z-index: 2;
}
`;
document.head.appendChild(galleryModalStyle);
