/* Self-learning course runtime: progress, done marks, autosaved notes, portfolio export, optional SCORM bridge.
   Storage: localStorage keys "mc|<course>|<key>". Everything stays in the learner's browser (no server, no tracking). */
(function () {
  var data = JSON.parse(document.getElementById('mc-data').textContent);
  var P = 'mc|' + data.course + '|';
  var store = {
    get: function (k) { try { return localStorage.getItem(P + k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(P + k, v); } catch (e) {} },
    keys: function () {
      var out = [];
      try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf(P) === 0) out.push(k.slice(P.length)); } } catch (e) {}
      return out;
    }
  };
  var scorm = window.MCSCORM && window.MCSCORM.start(data);
  if (scorm) scorm.restore(store);

  function $(s, el) { return (el || document).querySelector(s); }
  function $$(s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); }

  // --- unit page ------------------------------------------------------------------------------
  var blocks = $$('.block[data-block]');
  var toc = $('.toc');
  if (toc) {
    blocks.forEach(function (b) {
      var li = document.createElement('li');
      li.setAttribute('data-for', b.id);
      li.innerHTML = '<a href="#' + b.id + '"><span></span><span class="m">' + b.getAttribute('data-minutes') + "'</span></a>";
      li.querySelector('span').textContent = b.getAttribute('data-title');
      toc.appendChild(li);
    });
  }
  function refresh() {
    var total = 0, done = 0;
    blocks.forEach(function (b) {
      var m = parseInt(b.getAttribute('data-minutes'), 10) || 0;
      var isDone = store.get('done|' + b.id) === '1';
      total += m; if (isDone) done += m;
      b.classList.toggle('is-done', isDone);
      var cb = $('input[data-done]', b); if (cb) cb.checked = isDone;
      var li = toc && $('li[data-for="' + b.id + '"]', toc); if (li) li.classList.toggle('is-done', isDone);
    });
    if (blocks.length) {
      var pct = total ? Math.round(done / total * 100) : 0;
      var bar = $('.progress .bar'); if (bar) bar.style.width = pct + '%';
      var lab = $('.progress-label'); if (lab) lab.textContent = pct + ' %';
      if (scorm) scorm.progress(done === total, pct);
    }
    $$('.unit-card[data-unit]').forEach(function (card) {
      var u = data.units.filter(function (x) { return x.id === card.getAttribute('data-unit'); })[0];
      if (!u || !u.blocks.length) return;
      var n = u.blocks.filter(function (id) { return store.get('done|' + id) === '1'; }).length;
      var bar = $('.unit-card-progress .bar', card); if (bar) bar.style.width = Math.round(n / u.blocks.length * 100) + '%';
    });
  }
  $$('input[data-done]').forEach(function (cb) {
    cb.addEventListener('change', function () {
      store.set('done|' + cb.getAttribute('data-done'), cb.checked ? '1' : '0');
      if (scorm) { scorm.location(cb.getAttribute('data-done')); scorm.save(store); }
      refresh();
    });
  });

  // --- notes: autosave ----------------------------------------------------------------------------
  $$('textarea[data-save]').forEach(function (ta) {
    var key = 'note|' + ta.getAttribute('data-save');
    var saved = store.get(key);
    if (saved) { try { ta.value = JSON.parse(saved).text; ta.classList.add('saved'); } catch (e) {} }
    var timer;
    ta.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        store.set(key, JSON.stringify({ unit: data.unit, label: ta.getAttribute('data-label'), text: ta.value, t: new Date().toISOString() }));
        ta.classList.add('saved');
        if (scorm) scorm.save(store);
      }, 400);
    });
  });

  // --- portfolio export ---------------------------------------------------------------------------
  function portfolio() {
    var notes = store.keys().filter(function (k) { return k.indexOf('note|') === 0; }).map(function (k) {
      try { var o = JSON.parse(store.get(k)); o.key = k.slice(5); return o; } catch (e) { return null; }
    }).filter(function (o) { return o && o.text && o.text.trim(); });
    var lines = ['# Portfolio · ' + data.title, '', 'Course: ' + data.course + ' · exported ' + new Date().toISOString().slice(0, 10), ''];
    data.units.forEach(function (u) {
      var mine = notes.filter(function (n) { return n.unit === u.id || n.key.indexOf(':' + u.id + '.') > 0; });
      var doneN = u.blocks.filter(function (id) { return store.get('done|' + id) === '1'; }).length;
      lines.push('## ' + u.id + ' · ' + u.title, '', 'Progress: ' + doneN + '/' + u.blocks.length + ' blocks done', '');
      mine.sort(function (a, b) { return a.key < b.key ? -1 : 1; }).forEach(function (n) {
        lines.push('### ' + (n.label || n.key), '', n.text.trim(), '', '<sub>' + n.key + ' · ' + (n.t || '').slice(0, 16) + '</sub>', '');
      });
    });
    var blob = new Blob([lines.join('\n')], { type: 'text/markdown' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = data.course + '_portfolio_' + new Date().toISOString().slice(0, 10) + '.md';
    document.body.appendChild(a); a.click(); a.remove();
  }
  $$('.portfolio-btn').forEach(function (b) { b.addEventListener('click', portfolio); });

  refresh();
  if (scorm && !blocks.length) scorm.progress(true, 100);   // overview page: completed on open
})();
