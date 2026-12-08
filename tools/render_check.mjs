// QG5 render check: open built pages / simulations in headless Chrome, report JavaScript errors,
// failed local requests and empty canvases, and optionally save screenshots.
//
// Usage:  node tools/render_check.mjs [--shots DIR] [--click SELECTOR] [--hash ID] [--keys K1,K2] FILE.html ...
//         Serves only the current folder (or RENDER_ROOT) on 127.0.0.1; files must lie inside it.
// Needs:  puppeteer-core (npm install puppeteer-core in tools/, or set PUPPETEER_DIR to a folder whose
//         node_modules contains it) and Chrome (macOS default path, or set CHROME_PATH).
import http from 'http';
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';

const args = process.argv.slice(2);
let shots = null, click = null, hash = '', keys = [];
const files = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--shots') shots = args[++i];
  else if (args[i] === '--click') click = args[++i];
  else if (args[i] === '--hash') hash = '#' + args[++i];
  else if (args[i] === '--keys') keys = args[++i].split(',');   // e.g. ArrowRight,ArrowRight
  else files.push(path.resolve(args[i]));
}
if (!files.length) { console.error('usage: node tools/render_check.mjs [--shots DIR] FILE.html ...'); process.exit(2); }

const base = process.env.PUPPETEER_DIR ? path.join(process.env.PUPPETEER_DIR, 'x.js') : import.meta.url;
const puppeteer = createRequire(base)('puppeteer-core');
const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ROOT = path.resolve(process.env.RENDER_ROOT || process.cwd());   // only this folder is served
for (const f of files) if (!f.startsWith(ROOT + path.sep)) { console.error(`outside ${ROOT}: ${f}`); process.exit(2); }
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json' };

const server = http.createServer((req, res) => {
  const file = path.normalize(decodeURIComponent(req.url.split('?')[0]));
  const full = path.join(ROOT, file);
  if (!full.startsWith(ROOT + path.sep)) { res.writeHead(403); return res.end(); }
  fs.readFile(full, (err, data) => {
    if (err) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
    res.end(data);
  });
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const port = server.address().port;
const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new' });
let bad = 0;
for (const f of files) {
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 760, deviceScaleFactor: 1 });
  const problems = [];
  page.on('pageerror', e => problems.push('JS error: ' + e.message));
  page.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) problems.push('console: ' + m.text()); });
  page.on('requestfailed', r => { if (r.url().includes('127.0.0.1')) problems.push('request failed: ' + r.url()); });
  page.on('response', r => { if (r.status() >= 400 && r.url().includes('127.0.0.1') && !r.url().endsWith('/favicon.ico')) problems.push(r.status() + ' ' + r.url().split(String(port))[1]); });
  const url = `http://127.0.0.1:${port}/${path.relative(ROOT, f).split(path.sep).join('/')}${hash}`;
  await page.goto(url, { waitUntil: 'networkidle0', timeout: 30000 }).catch(e => problems.push('load: ' + e.message));
  if (click) { await page.click(click).catch(() => {}); }
  for (const k of keys) { await page.keyboard.press(k); await new Promise(r => setTimeout(r, 120)); }
  await new Promise(r => setTimeout(r, 900));
  const info = await page.evaluate(() => {
    const blank = [...document.querySelectorAll('canvas')].filter(c => {
      if (!c.width || !c.height) return true;
      try {
        const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
        for (let i = 3; i < d.length; i += 4 * 97) if (d[i] !== 0) return false;
        return true;
      } catch (e) { return false; }
    }).length;
    return { title: document.title, canvases: document.querySelectorAll('canvas').length, blank, iframes: document.querySelectorAll('iframe').length };
  });
  if (info.blank) problems.push(`${info.blank} of ${info.canvases} canvas(es) are empty`);
  if (shots) {
    fs.mkdirSync(shots, { recursive: true });
    await page.screenshot({ path: path.join(shots, path.basename(path.dirname(f)) + '_' + path.basename(f, '.html') + '.png') });
  }
  bad += problems.length > 0;
  console.log(`${problems.length ? '✗' : '✓'} ${path.relative(process.cwd(), f)} · "${info.title}" · canvases ${info.canvases} · iframes ${info.iframes}`);
  problems.forEach(p => console.log('    ' + p));
  await page.close();
}
await browser.close();
server.close();
process.exit(bad ? 1 : 0);
