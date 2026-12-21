document.querySelectorAll('[data-showcase]').forEach((carousel) => {
  const track = carousel.querySelector('[data-showcase-track]');
  const strip = track.querySelector('[data-showcase-strip]');
  const cards = [...strip.children];
  const arrows = [...carousel.querySelectorAll('[data-showcase-step]')];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const speed = Math.max(8, Math.min(20, (Number(carousel.dataset.speed) || 40) * 0.3));
  const direction = getComputedStyle(track).direction === 'rtl' ? -1 : 1;
  let visible = !('IntersectionObserver' in window);
  let holding = false;
  let keyboard = false;
  let frame = 0;
  let timer = 0;
  let lastTime = 0;
  let position = 0;
  let period = 0;
  let stride = 0;
  let width = 0;

  // Mirror the same cards at each edge. Screen readers and Tab use the original set.
  function duplicateCards() {
    return cards.map((card) => {
      const copy = card.cloneNode(true);
      copy.setAttribute('aria-hidden', 'true');
      copy.querySelector('a').tabIndex = -1;
      return copy;
    });
  }

  const before = duplicateCards();
  const after = duplicateCards();
  strip.prepend(...before);
  strip.append(...after);
  arrows.forEach((arrow) => { arrow.hidden = false; });
  carousel.classList.add('is-enhanced');

  function offset(card) {
    return card.getBoundingClientRect().x;
  }

  function scroll(position, behavior = 'instant') {
    track.scrollTo({ left: position * direction, behavior });
  }

  function intoMiddle(value) {
    return period + ((value % period) + period) % period;
  }

  function stop() {
    cancelAnimationFrame(frame);
    clearTimeout(timer);
    frame = 0;
    lastTime = 0;
    strip.style.removeProperty('--showcase-fraction');
  }

  function animate(now) {
    if (lastTime) {
      // A stale frame must not cause a visible leap after a stalled tab.
      position = intoMiddle(position + Math.min(now - lastTime, 50) * speed / 1000);
      const pixel = Math.trunc(position);
      if (Math.abs(track.scrollLeft) !== pixel) scroll(pixel);
      strip.style.setProperty('--showcase-fraction', `${(pixel - position) * direction}px`);
    }
    lastTime = now;
    frame = requestAnimationFrame(animate);
  }

  function schedule(delay = 0) {
    stop();
    if (!period || reduced.matches || holding || !visible || document.hidden ||
        (keyboard && carousel.contains(document.activeElement))) return;

    timer = setTimeout(() => {
      const current = direction * track.scrollLeft;
      // Native scrolling can round the middle boundary down by a fraction of a pixel.
      position = Math.abs(current - period) < 1 ? period : intoMiddle(current);
      frame = requestAnimationFrame(animate);
    }, delay);
  }

  function measure() {
    if (width === track.clientWidth) return;
    const relative = period ? (direction * track.scrollLeft) / period : 0;
    width = track.clientWidth;
    stop();
    period = Math.abs(offset(after[0]) - offset(cards[0]));
    stride = Math.abs(offset(cards[1]) - offset(cards[0]));
    if (!period) return;
    scroll(intoMiddle(relative * period));
    schedule();
  }

  arrows.forEach((arrow) => arrow.addEventListener('click', () => {
    stop();
    const current = intoMiddle(direction * track.scrollLeft);
    if (Math.abs(direction * track.scrollLeft - current) > 2) scroll(current);
    const step = Number(arrow.dataset.showcaseStep);
    const index = (current - period) / stride;
    const next = step > 0 ? Math.floor(index + .02) + 1 : Math.ceil(index - .02) - 1;
    scroll(period + next * stride, reduced.matches ? 'instant' : 'smooth');
    schedule(1800);
  }));

  document.addEventListener('pointerdown', (event) => {
    if (!event.isPrimary) return;
    const wasKeyboard = keyboard;
    keyboard = false;
    holding = track.contains(event.target) && event.button === 0;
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
    schedule(1800);
  }

  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  window.addEventListener('blur', release);
  track.addEventListener('wheel', (event) => {
    if (event.deltaX || event.shiftKey) schedule(1800);
  }, { passive: true });
  carousel.addEventListener('focusin', () => { if (keyboard) schedule(); });
  carousel.addEventListener('focusout', () => {
    if (keyboard) setTimeout(() => schedule(), 0);
  });
  document.addEventListener('visibilitychange', () => schedule());
  reduced.addEventListener('change', () => schedule());
  if ('ResizeObserver' in window) {
    new ResizeObserver(measure).observe(track);
  } else {
    window.addEventListener('resize', measure);
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      if (visible === entry.isIntersecting) return;
      visible = entry.isIntersecting;
      schedule();
    }).observe(track);
  }
  measure();
});
