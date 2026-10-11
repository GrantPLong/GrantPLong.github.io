// Elements are queried once, not on every scroll event.
const navbar = document.getElementById('navbar');
const topbutton = document.getElementById('topbutton');

// Last known state; DOM is written only when a state actually changes.
let scrolled = false;
let topVisible = false;

function onScroll() {
    const y = window.scrollY;

    // Navbar color is handled by the .scrolled class in style.css.
    const nowScrolled = y > 10;
    if (nowScrolled !== scrolled) {
        scrolled = nowScrolled;
        navbar.classList.toggle('scrolled', scrolled);
    }

    // Show the back-to-top button after 300 px.
    const nowTop = y > 300;
    if (nowTop !== topVisible) {
        topVisible = nowTop;
        topbutton.style.display = topVisible ? 'block' : 'none';
    }
}

// passive: true tells the browser this handler never calls preventDefault().
window.addEventListener('scroll', onScroll, { passive: true });
onScroll(); // set the correct state if the page loads already scrolled

topbutton.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
});
