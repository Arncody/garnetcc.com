document.querySelectorAll('[data-showcase]').forEach((carousel) => {
  const track = carousel.querySelector('[data-showcase-track]');
  const cards = [...track.children];
  const arrows = [...carousel.querySelectorAll('[data-showcase-step]')];
  const rotation = carousel.querySelector('[data-showcase-rotation]');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const mouse = window.matchMedia('(hover: hover) and (pointer: fine)');
  const speed = Number(carousel.dataset.speed) || 40;
  let timer;
  let visible = false;
  let paused = false;
  let hovered = false;

  function move(step) {
    const rtl = getComputedStyle(track).direction === 'rtl';
    const direction = rtl ? -1 : 1;
    const position = direction * track.scrollLeft;
    const limit = track.scrollWidth - track.clientWidth;
    const stride = Math.abs(cards[1].offsetLeft - cards[0].offsetLeft);
    let target = position + stride * step;
    const wrapping = step > 0 ? position >= limit - 2 : position <= 2;
    if (wrapping) target = step > 0 ? 0 : limit;
    track.scrollTo({
      left: direction * Math.min(limit, Math.max(0, target)),
      behavior: reduced.matches || wrapping ? 'instant' : 'smooth',
    });
  }

  function schedule() {
    clearTimeout(timer);
    const scrollable = track.scrollWidth - track.clientWidth > 2;
    arrows.forEach((arrow) => { arrow.hidden = !scrollable; });
    rotation.hidden = !scrollable || reduced.matches;
    carousel.classList.toggle('is-enhanced', scrollable);
    if (!scrollable || reduced.matches || paused || hovered || !visible ||
        document.hidden || carousel.contains(document.activeElement)) return;
    const delay = Math.max(3500, Math.min(14000, cards[0].offsetWidth / speed * 1000));
    timer = setTimeout(() => {
      move(1);
      schedule();
    }, delay);
  }

  arrows.forEach((arrow) => arrow.addEventListener('click', () => move(Number(arrow.dataset.showcaseStep))));
  rotation.addEventListener('click', () => {
    paused = !paused;
    rotation.setAttribute('aria-label', paused ? rotation.dataset.play : rotation.dataset.pause);
    rotation.firstElementChild.textContent = paused ? '▶' : 'Ⅱ';
    schedule();
  });
  carousel.addEventListener('pointerenter', () => { if (mouse.matches) hovered = true; schedule(); });
  carousel.addEventListener('pointerleave', () => { hovered = false; schedule(); });
  carousel.addEventListener('focusin', schedule);
  carousel.addEventListener('focusout', () => setTimeout(schedule, 0));
  track.addEventListener('scrollend', schedule);
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', schedule);
  window.addEventListener('resize', schedule);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }).observe(track);
  }
  schedule();
});
