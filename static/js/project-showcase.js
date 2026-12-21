document.querySelectorAll('[data-showcase]').forEach((carousel) => {
  const track = carousel.querySelector('[data-showcase-track]');
  const cards = [...track.children];
  const arrows = [...carousel.querySelectorAll('[data-showcase-step]')];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const speed = Number(carousel.dataset.speed) || 40;
  let timer;
  let visible = !('IntersectionObserver' in window);
  let holding = false;

  function move(step) {
    const direction = getComputedStyle(track).direction === 'rtl' ? -1 : 1;
    const position = direction * track.scrollLeft;
    const limit = track.scrollWidth - track.clientWidth;
    const stride = Math.abs(cards[1].offsetLeft - cards[0].offsetLeft);
    const wrapping = step > 0 ? position >= limit - 2 : position <= 2;
    const target = wrapping ? (step > 0 ? 0 : limit) : position + stride * step;
    track.scrollTo({
      left: direction * Math.min(limit, Math.max(0, target)),
      behavior: reduced.matches || wrapping ? 'instant' : 'smooth',
    });
  }

  function schedule(afterInput = false) {
    clearTimeout(timer);
    const scrollable = track.scrollWidth - track.clientWidth > 2;
    arrows.forEach((arrow) => { arrow.hidden = !scrollable; });
    carousel.classList.toggle('is-enhanced', scrollable);
    if (!scrollable || reduced.matches || holding || !visible ||
        document.hidden || carousel.querySelector(':focus-visible')) return;
    const delay = Math.max(2500, Math.min(5200, cards[0].offsetWidth / speed * 500));
    timer = setTimeout(() => {
      move(1);
      schedule();
    }, afterInput ? delay + 2400 : delay);
  }

  arrows.forEach((arrow) => arrow.addEventListener('click', () => {
    move(Number(arrow.dataset.showcaseStep));
    schedule(true);
  }));
  track.addEventListener('pointerdown', () => { holding = true; schedule(); });
  function release() {
    if (!holding) return;
    holding = false;
    schedule(true);
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  track.addEventListener('wheel', (event) => {
    if (event.deltaX || event.shiftKey) schedule(true);
  }, { passive: true });
  carousel.addEventListener('focusin', () => schedule());
  carousel.addEventListener('focusout', () => setTimeout(schedule, 0));
  document.addEventListener('visibilitychange', () => schedule());
  reduced.addEventListener('change', () => schedule());
  window.addEventListener('resize', () => schedule());
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      schedule();
    }).observe(track);
  }
  schedule();
});
