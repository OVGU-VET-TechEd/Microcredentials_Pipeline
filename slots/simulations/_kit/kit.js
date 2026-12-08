/* sim kit: URL presets (?name=value), bound controls, seeded random numbers, HiDPI canvas */
var Q = new URLSearchParams(location.search);
function $(s) { return document.querySelector(s); }
function ctl(n) { return document.querySelector('[data-var="' + n + '"]'); }
function val(n) {
  var el = ctl(n);
  if (el.type === 'checkbox') return el.checked ? 1 : 0;
  if (el.tagName === 'SELECT') return el.value;
  return parseFloat(el.value);
}
function setVal(n, v) { var el = ctl(n); if (el.type === 'checkbox') el.checked = !!v; else el.value = v; show(el); }
function show(el) {
  var out = el.parentNode.querySelector('output');
  if (!out) return;
  var d = el.getAttribute('data-digits');
  out.textContent = d === null ? el.value : parseFloat(el.value).toFixed(+d);
}
function bind(onChange) {
  Array.prototype.forEach.call(document.querySelectorAll('[data-var]'), function (el) {
    var n = el.getAttribute('data-var');
    if (Q.has(n)) { if (el.type === 'checkbox') el.checked = Q.get(n) === '1' || Q.get(n) === 'true'; else el.value = Q.get(n); }
    show(el);
    el.addEventListener('input', function () { show(el); onChange(n); });
    el.addEventListener('change', function () { show(el); onChange(n); });
  });
}
function rng(seed) {
  var s = (seed | 0) || 1;
  return function () {
    s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}
function gauss(r) { var u = 0, v = 0; while (!u) u = r(); while (!v) v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }
function fit(c) {
  var r = c.getBoundingClientRect(), d = window.devicePixelRatio || 1;
  c.width = Math.max(1, Math.round(r.width * d)); c.height = Math.max(1, Math.round(r.height * d));
  var x = c.getContext('2d'); x.setTransform(d, 0, 0, d, 0, 0);
  return { ctx: x, w: r.width, h: r.height };
}
function css(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
function onResize(fn) { var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fn, 80); }); }
