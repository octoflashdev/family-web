// Wake Up Your Friend site, small interactive bits.

(function () {
  document.documentElement.classList.add('js'); // enables scroll-reveal only when JS runs

  // Reveal on scroll
  const reveal = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => e.isIntersecting && e.target.classList.add('visible')),
      { threshold: 0.12 }
    );
    reveal.forEach((el) => io.observe(el));
  } else {
    reveal.forEach((el) => el.classList.add('visible'));
  }

  // Screenshot gallery: arrows, plus mouse drag-to-scroll (touch swipes natively).
  const shots = document.getElementById('shots');
  const shotsPrev = document.getElementById('shots-prev');
  const shotsNext = document.getElementById('shots-next');
  if (shots) {
    if (shotsPrev && shotsNext) {
      const step = () => Math.max(240, Math.round(shots.clientWidth * 0.8));
      shotsPrev.addEventListener('click', () => shots.scrollBy({ left: -step(), behavior: 'smooth' }));
      shotsNext.addEventListener('click', () => shots.scrollBy({ left: step(), behavior: 'smooth' }));
    }
    shots.addEventListener('dragstart', (e) => e.preventDefault());
    let dragging = false;
    let startX = 0;
    let startLeft = 0;
    shots.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      // Let the visible horizontal scrollbar handle its own drags.
      const rect = shots.getBoundingClientRect();
      if (e.clientY - rect.top > shots.clientHeight) return;
      dragging = true;
      startX = e.clientX;
      startLeft = shots.scrollLeft;
      shots.classList.add('dragging');
      shots.setPointerCapture(e.pointerId);
    });
    shots.addEventListener('pointermove', (e) => {
      if (!dragging) return;
      shots.scrollLeft = startLeft - (e.clientX - startX);
    });
    const endDrag = (e) => {
      if (!dragging) return;
      dragging = false;
      shots.classList.remove('dragging');
      try { shots.releasePointerCapture(e.pointerId); } catch (_) {}
    };
    shots.addEventListener('pointerup', endDrag);
    shots.addEventListener('pointercancel', endDrag);
  }

  // Support email, assembled on click so plain-text scrapers do not harvest it.
  const emailReveal = document.getElementById('email-reveal');
  const emailSlot = document.getElementById('email-slot');
  if (emailReveal && emailSlot) {
    emailReveal.addEventListener('click', () => {
      const parts = ['octoflash', 'sup', 'gmail', 'com'];
      const address = parts[0] + '.' + parts[1] + '@' + parts[2] + '.' + parts[3];
      const link = document.createElement('a');
      link.href = 'mailto:' + address;
      link.textContent = address;
      emailSlot.replaceChildren(link);
      emailSlot.hidden = false;
      emailReveal.hidden = true;
    });
  }
})();
