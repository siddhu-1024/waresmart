// Automatically highlight the active sidebar link
document.addEventListener("DOMContentLoaded", function() {
    let currentPath = window.location.pathname;
    let navLinks = document.querySelectorAll('.sidebar-link');
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
});