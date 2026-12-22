document.querySelectorAll('[data-hero-gallery]').forEach((gallery) => {
  const track = gallery.querySelector('[data-hero-gallery-track]');
  const slides = [...track.children];
  if (slides.length < 2) return;

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const position = gallery.querySelector('[data-hero-gallery-position]');
  const counter = position.querySelector('[data-hero-gallery-index]');
  const total = position.querySelector('[data-hero-gallery-total]');
  const announcement = position.querySelector('[data-hero-gallery-announcement]');
  const steps = [...position.querySelectorAll('[data-hero-gallery-mark]')];
  const localizedNumber = new Intl.NumberFormat(document.documentElement.lang);
  const formatCount = (value) => String(value).padStart(2, '0');
  let active = -1;
  let pending = null;
  let idleTimer;

  const slideWidth = () => slides[0].getBoundingClientRect().width || 1;
  const current = () => Math.min(slides.length - 1, Math.max(0, Math.round(track.scrollLeft / slideWidth())));

  function update() {
    const index = current();
    if (active === index) return;
    if (active >= 0) steps[active].classList.remove('is-current');
    active = index;
    steps[index].classList.add('is-current');
    counter.textContent = formatCount(index + 1);
    // Leave the live announcement to the final, settled position.
  }

  function settle() {
    clearTimeout(idleTimer);
    pending = null;
    update();
    announcement.textContent = `${localizedNumber.format(active + 1)} ${announcement.dataset.of} ${localizedNumber.format(slides.length)}`;
  }

  function move(direction) {
    const next = ((pending ?? current()) + direction + slides.length) % slides.length;
    pending = next;
    clearTimeout(idleTimer);
    track.scrollTo({ left: next * slideWidth(), behavior: reduced.matches ? 'instant' : 'smooth' });
    idleTimer = setTimeout(settle, 180);
  }

  total.textContent = formatCount(slides.length);
  position.hidden = false;
  for (const button of gallery.querySelectorAll('[data-hero-gallery-step]')) {
    button.hidden = false;
    button.addEventListener('click', () => move(Number(button.dataset.heroGalleryStep)));
  }
  track.addEventListener('scroll', () => {
    update();
    clearTimeout(idleTimer);
    idleTimer = setTimeout(settle, 150);
  }, { passive: true });
  track.addEventListener('pointerdown', () => { pending = null; });
  track.addEventListener('keydown', (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  });
  gallery.classList.add('is-enhanced');
  update();
});
