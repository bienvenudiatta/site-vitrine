const nav = document.querySelector("[data-nav]");
const toggle = document.querySelector("[data-nav-toggle]");
const header = document.querySelector(".site-header");

if (nav && toggle) {
    toggle.addEventListener("click", () => {
        nav.classList.toggle("is-open");
    });
}

if (header) {
    const updateHeaderState = () => {
        header.classList.toggle("is-scrolled", window.scrollY > 80);
    };

    updateHeaderState();
    window.addEventListener("scroll", updateHeaderState, { passive: true });
}

const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
        }
    });
}, { threshold: 0.15 });

document.querySelectorAll(".reveal").forEach((item) => observer.observe(item));
