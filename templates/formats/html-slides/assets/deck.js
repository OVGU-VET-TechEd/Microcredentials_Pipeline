/* HTML presentation · keys: → / Space / PageDown next · ← / PageUp back · N notes · F fullscreen · O overview · Home/End */
(function () {
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var count = document.querySelector('.deck-count');
  var bar = document.querySelector('.deck-progress span');
  var i = 0;
  function steps(s) { return Array.prototype.slice.call(s.querySelectorAll('.step')); }
  function show(n, revealAll) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach(function (s, k) {
      s.classList.toggle('active', k === i);
      steps(s).forEach(function (st) { st.classList.toggle('hidden', !(k < i || (k === i && revealAll))); });
    });
    if (count) count.textContent = (i + 1) + ' / ' + slides.length;
    if (bar) bar.style.width = ((i + 1) / slides.length * 100) + '%';
    if (location.hash !== '#' + (i + 1)) history.replaceState(null, '', '#' + (i + 1));
  }
  function next() {
    var hidden = steps(slides[i]).filter(function (st) { return st.classList.contains('hidden'); });
    if (hidden.length) { hidden[0].classList.remove('hidden'); return; }
    if (i < slides.length - 1) show(i + 1);
  }
  function prev() {
    var shown = steps(slides[i]).filter(function (st) { return !st.classList.contains('hidden'); });
    if (shown.length) { shown[shown.length - 1].classList.add('hidden'); return; }
    if (i > 0) show(i - 1, true);
  }
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === ' ' || k === 'PageDown') { e.preventDefault(); next(); }
    else if (k === 'ArrowLeft' || k === 'PageUp') { e.preventDefault(); prev(); }
    else if (k === 'Home') show(0);
    else if (k === 'End') show(slides.length - 1, true);
    else if (k === 'n' || k === 'N') document.body.classList.toggle('show-notes');
    else if (k === 'o' || k === 'O') document.body.classList.toggle('overview');
    else if (k === 'f' || k === 'F') {
      if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen();
    }
  });
  slides.forEach(function (s, k) {
    s.addEventListener('click', function () {
      if (document.body.classList.contains('overview')) { document.body.classList.remove('overview'); show(k, true); }
    });
  });
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) { if (dx < 0) next(); else prev(); }
    x0 = null;
  });
  var start = parseInt((location.hash || '#1').slice(1), 10);
  show(isNaN(start) ? 0 : start - 1);
})();
