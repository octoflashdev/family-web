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
