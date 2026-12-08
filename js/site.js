/* Shared behaviour: nav state, decipher titles, cursor spotlight, hero parallax, reveal, tilt, toast. */
{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const page = document.body.dataset.page;
document.querySelectorAll('nav.top ul a').forEach(a => { if (a.dataset.p === page) a.setAttribute('aria-current', 'page'); });
const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

/* decipher effect on titles (text stays in the HTML for screen readers) */
const GL = '!<>-_\\/[]{}=+*^?#ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
function decipher(el) {
  const final = el.textContent; if (RM || !final.trim()) return;
  el.setAttribute('aria-label', final);
  let f = 0; const total = 18;
  const tick = () => {
    f++;
    el.textContent = [...final].map((ch, i) => ch === ' ' ? ' ' : (i / final.length < f / total ? ch : GL[Math.floor(Math.random() * GL.length)])).join('');
    if (f < total) requestAnimationFrame(() => setTimeout(tick, 28)); else el.textContent = final;
  };
  tick();
}
document.querySelectorAll('[data-decipher]').forEach(decipher);

/* cursor spotlight + hero parallax */
if (!RM && matchMedia('(pointer:fine)').matches) {
  const bg = document.querySelector(".hero.home .m-fig img") && getComputedStyle(document.querySelector(".mhero")).display!=="none" ? document.querySelector(".hero.home .m-fig img") : document.querySelector(".hero img.bg");
  addEventListener('pointermove', e => {
    document.body.style.setProperty('--mx', e.clientX + 'px');
    document.body.style.setProperty('--my', e.clientY + 'px');
    if (bg) { bg.style.setProperty('--px', ((e.clientX / innerWidth - .5) * -14) + 'px'); bg.style.setProperty('--py', ((e.clientY / innerHeight - .5) * -10) + 'px'); }
  }, { passive: true });
  /* tilt on panels */
  document.querySelectorAll('.panel').forEach(p => {
    p.addEventListener('pointermove', e => { const r = p.getBoundingClientRect(); p.style.setProperty('--ry', ((e.clientX - r.left) / r.width - .5) * 8 + 'deg'); p.style.setProperty('--rx', ((e.clientY - r.top) / r.height - .5) * -8 + 'deg'); });
    p.addEventListener('pointerleave', () => { p.style.setProperty('--rx', 0); p.style.setProperty('--ry', 0); });
  });
}

/* reveal on scroll */
const io = 'IntersectionObserver' in window && !RM ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' }) : null;
window.reveal = root => (root || document).querySelectorAll('.rv:not(.in)').forEach(el => io ? io.observe(el) : el.classList.add('in'));
reveal();

/* count-up numbers */
document.querySelectorAll('[data-count]').forEach(el => {
  const n = +el.dataset.count; if (RM) { el.textContent = n; return; }
  const ob = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; ob.disconnect(); const t0 = performance.now();
    const step = t => { const k = Math.min(1, (t - t0) / 900); el.textContent = Math.round(n * (1 - (1 - k) ** 3)); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); });
  ob.observe(el);
});

/* translation helper: window.TR is set per language in the page head */
window.tr = (s, ...a) => String((window.TR && window.TR[s]) || s).replace(/\{(\d)\}/g, (_, i) => a[+i]);

/* toast */
window.toast = msg => { let t = document.querySelector('.toast'); if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); } t.textContent = msg; t.classList.add('on'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), 1600); };
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => { try { await navigator.clipboard.writeText(b.dataset.copy); toast(tr('Copied')); } catch (e) { toast(tr('Copy not allowed here')); } }));

/* escape helper */
window.esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
