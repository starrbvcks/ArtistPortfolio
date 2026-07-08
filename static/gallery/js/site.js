(() => {
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const revealItems = document.querySelectorAll(".reveal, .reveal-image");

    if (reducedMotion || !("IntersectionObserver" in window)) {
        revealItems.forEach((item) => item.classList.add("is-visible"));
    } else {
        const revealObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        revealObserver.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.16, rootMargin: "0px 0px -8% 0px" }
        );

        revealItems.forEach((item) => revealObserver.observe(item));
    }

    const strips = Array.from(document.querySelectorAll("[data-strip]"));
    const canMoveStrip = strips.length && !reducedMotion && window.matchMedia("(min-width: 641px)").matches;

    if (canMoveStrip) {
        const moveStrip = () => {
            strips.forEach((strip, index) => {
                const rect = strip.getBoundingClientRect();
                const viewport = window.innerHeight || document.documentElement.clientHeight;
                const progress = Math.min(1, Math.max(0, (viewport - rect.top) / (viewport + rect.height)));
                const maxShift = Math.min(index === 0 ? 180 : 260, Math.max(0, strip.scrollWidth - window.innerWidth + 80));
                strip.style.setProperty("--strip-shift", `${progress * -maxShift}px`);
            });
        };

        moveStrip();
        window.addEventListener("scroll", moveStrip, { passive: true });
        window.addEventListener("resize", moveStrip);
    }

    const navLinks = Array.from(document.querySelectorAll(".nav-links a"));
    const sections = navLinks
        .map((link) => document.querySelector(link.getAttribute("href")))
        .filter(Boolean);

    if ("IntersectionObserver" in window && sections.length) {
        const sectionObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    const activeLink = navLinks.find((link) => link.getAttribute("href") === `#${entry.target.id}`);
                    if (activeLink) {
                        activeLink.toggleAttribute("aria-current", entry.isIntersecting);
                    }
                });
            },
            { threshold: 0.42 }
        );

        sections.forEach((section) => sectionObserver.observe(section));
    }
})();
