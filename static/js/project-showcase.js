document.querySelectorAll('[data-showcase]').forEach((carousel) => {
  const track = carousel.querySelector('[data-showcase-track]');
  const cards = [...track.children];
  const arrows = [...carousel.querySelectorAll('[data-showcase-step]')];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const speed = Number(carousel.dataset.speed) || 40;
  let timer;
  let visible = !('IntersectionObserver' in window);
  let holding = false;
  let keyboard = false;
  let started = false;
  let width = track.clientWidth;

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
    if (!scrollable || reduced.matches || holding || !visible || document.hidden ||
        (keyboard && carousel.contains(document.activeElement))) return;

    const cadence = Math.max(2400, Math.min(4800, cards[0].offsetWidth / speed * 450));
    const delay = started ? cadence : 1100;
    timer = setTimeout(() => {
      started = true;
      move(1);
      schedule();
    }, afterInput ? delay + 1700 : delay);
  }

  arrows.forEach((arrow) => arrow.addEventListener('click', () => {
    move(Number(arrow.dataset.showcaseStep));
    schedule(true);
  }));
  document.addEventListener('pointerdown', (event) => {
    const wasKeyboard = keyboard;
    keyboard = false;
    holding = track.contains(event.target) && event.isPrimary && event.button === 0;
    if (holding || wasKeyboard) schedule();
  });
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Tab' && !carousel.contains(event.target)) return;
    keyboard = true;
    schedule();
  });

  function release() {
    if (!holding) return;
    holding = false;
    schedule(true);
  }

  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  window.addEventListener('blur', release);
  track.addEventListener('wheel', (event) => {
    if (event.deltaX || event.shiftKey) schedule(true);
  }, { passive: true });
  carousel.addEventListener('focusin', () => { if (keyboard) schedule(); });
  carousel.addEventListener('focusout', () => setTimeout(schedule, 0));
  document.addEventListener('visibilitychange', () => schedule());
  reduced.addEventListener('change', () => schedule());
  window.addEventListener('resize', () => {
    if (width === track.clientWidth) return;
    width = track.clientWidth;
    schedule();
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      if (visible === entry.isIntersecting) return;
      visible = entry.isIntersecting;
      schedule();
    }).observe(track);
  }
  schedule();
});
