#!/usr/bin/env node
// Turns a static design page (taste-v1, taste-v2) into a FigCraft command script: the page is rendered in
// headless Chrome at desktop and mobile widths, and every visible box, text run, image and inline SVG becomes
// a native FigCraft layer in one frame per width. Elements that clip their content become clipping frames.
// Motion is rendered at rest (prefers-reduced-motion), so a collage shows its first set.
//
// Adapted from Omango’s native-layer exporter for the approved erme2.com alternatives.
// Usage: node export-figcraft.mjs <built-page-folder> <build-root> <output-folder>
// Export operation only; responsive/browser validation uses the unmodified taste-skill scripts.
// Original usage (from website/design):
//   node html-to-figcraft.mjs taste-v1            -> taste-v1/taste-v1.commands.json
//   figcraft-cli run taste-v1/taste-v1.commands.json --out taste-v1/taste-v1.figcraft
// Needs Node 22+ and Google Chrome. Absolute image paths are written into the command JSON; rerun after moving.
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { readFile, writeFile, mkdtemp, mkdir, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

const dir = path.resolve(process.argv[2] || '');
if (!existsSync(path.join(dir, 'index.html'))) { console.error('usage: node html-to-figcraft.mjs <folder with index.html>'); process.exit(1); }
const name = path.basename(dir);
const rootDir = path.resolve(process.argv[3] || dir);
const outputDir = path.resolve(process.argv[4] || dir);
await mkdir(outputDir, { recursive: true });
const pageRoute = path.relative(rootDir, dir).split(path.sep).join('/') + '/';
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const WIDTHS = [[1440, 900, 'Desktop — home'], [390, 844, 'Mobile — home']];
const svgDir = path.join(outputDir, '.export-work', 'vectors');

// a tiny static server, so the page loads over http like the skill's checks
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp' };
const server = createServer(async (req, res) => {
  const p = path.join(rootDir, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  try { const b = await readFile(p.endsWith('/') ? p + 'index.html' : p); res.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
}).listen(0, '127.0.0.1');
await new Promise((r) => server.once('listening', r));
const base = `http://127.0.0.1:${server.address().port}/`;

const profile = await mkdtemp(path.join(tmpdir(), 'h2f-'));
const chrome = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--no-first-run', '--hide-scrollbars', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const wsUrl = await new Promise((resolve, reject) => {
  let buf = '';
  chrome.stderr.on('data', (d) => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) resolve(m[1]); });
  setTimeout(() => reject(new Error('Chrome did not start')), 20000);
});

let seq = 0; const pending = new Map();
const ws = new WebSocket(wsUrl);
await new Promise((r) => ws.addEventListener('open', r, { once: true }));
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { const { resolve, reject } = pending.get(m.id); pending.delete(m.id); m.error ? reject(new Error(m.error.message)) : resolve(m.result); } });
const send = (method, params = {}, sessionId) => new Promise((resolve, reject) => { const id = ++seq; pending.set(id, { resolve, reject }); ws.send(JSON.stringify({ id, method, params, sessionId })); });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// runs in the page: returns the flat list of boxes, texts, images and svgs, each with its clipping ancestor
function extract() {
  const out = [], ids = new Map();
  const vis = (el) => el.checkVisibility ? el.checkVisibility({ opacityProperty: true, visibilityProperty: true }) : true;
  const abs = (r) => ({ x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height });
  // Resolve CSS Color 4 mixes through the browser's colour engine as well as rgb().
  const colourCanvas = document.createElement('canvas'); colourCanvas.width = colourCanvas.height = 1;
  const colourContext = colourCanvas.getContext('2d', { willReadFrequently: true });
  const hex = (c) => { colourContext.clearRect(0, 0, 1, 1); colourContext.fillStyle = 'transparent'; colourContext.fillStyle = c; colourContext.fillRect(0, 0, 1, 1); const [r, g, b, alpha] = colourContext.getImageData(0, 0, 1, 1).data; if (!alpha) return null; return { hex: '#' + [r, g, b].map(v => v.toString(16).padStart(2, '0')).join(''), a: alpha / 255 }; };
  const shadows = (value) => value === 'none' ? [] : value.split(/,(?![^()]*\))/).map(part => {
    const match = part.match(/rgba?\([^)]+\)|color\([^)]+\)|oklab\([^)]+\)/);
    if (!match) return null;
    const colour = hex(match[0]); if (!colour) return null;
    const numbers = part.replace(match[0], '').replace('inset', '').match(/-?[\d.]+(?=px)/g)?.map(Number) || [];
    return { type: part.includes('inset') ? 'innerShadow' : 'dropShadow', color: colour.hex + Math.round(colour.a * 255).toString(16).padStart(2, '0'), offset: numbers.slice(0, 2), radius: numbers[2] || 0, spread: numbers[3] || 0 };
  }).filter(Boolean);
  const clipOf = (el) => { for (let p = el.parentElement; p; p = p.parentElement) if (ids.has(p)) return ids.get(p); return null; };
  const weight = (w) => ({ 100: 'Thin', 200: 'ExtraLight', 300: 'Light', 400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold' }[Math.round(w / 100) * 100] || 'Regular');
  const walk = (el) => {
    if (!(el instanceof Element) || !vis(el)) return;
    const tag = el.tagName.toLowerCase();
    if (['script', 'style', 'template', 'head', 'noscript', 'link', 'meta'].includes(tag) || el.classList.contains('skip-link') || el.classList.contains('skip') || el.classList.contains('vh')) return;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) { if (cs.display !== 'contents') return; }
    const box = { ...abs(r), effects: shadows(cs.boxShadow) };
    const bg = hex(cs.backgroundColor), bw = parseFloat(cs.borderTopWidth) || 0, bc = hex(['Top', 'Right', 'Bottom', 'Left'].map(side => parseFloat(cs[`border${side}Width`]) > 0 ? cs[`border${side}Color`] : null).find(Boolean) || cs.borderTopColor);
    // a gradient that fills the box (not a link's drawn underline, which is a sized background strip)
    const fullBg = /^(auto|auto auto|100% 100%|cover)$/.test(cs.backgroundSize.trim());
    const grad = /gradient\(/.test(cs.backgroundImage) && fullBg ? cs.backgroundImage : null;
    const radius = [cs.borderTopLeftRadius, cs.borderTopRightRadius, cs.borderBottomRightRadius, cs.borderBottomLeftRadius].map((v) => parseFloat(v) || 0);
    const clips = cs.overflow !== 'visible' && cs.overflow !== '' && tag !== 'html' && tag !== 'body' && (bg || grad || bw || radius.some(Boolean) || el.querySelector('img,svg'));
    const sides = ['Top', 'Right', 'Bottom', 'Left'].map((s) => parseFloat(cs[`border${s}Width`]) || 0);
    if (tag === 'img') {
      let iop = 1; for (let p = el; p; p = p.parentElement) iop *= +getComputedStyle(p).opacity;
      out.push({ kind: 'img', ...box, src: el.currentSrc || el.src, fit: cs.objectFit, radius, clip: clipOf(el), name: el.alt || 'image', opacity: iop });
      return;
    }
    if (tag === 'svg') {
      const s = el.cloneNode(true); s.setAttribute('width', box.w); s.setAttribute('height', box.h); s.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
      s.setAttribute('color', cs.color); s.style.color = cs.color;
      // bake the computed paint into each shape so the file stands alone
      const src = el.querySelectorAll('*'), dst = s.querySelectorAll('*');
      src.forEach((n, i) => { const c = getComputedStyle(n); for (const k of ['fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'stroke-dasharray', 'opacity', 'font-family', 'font-size', 'font-weight', 'text-anchor']) dst[i].setAttribute(k, c.getPropertyValue(k)); });
      let op = 1; for (let p = el; p; p = p.parentElement) op *= +getComputedStyle(p).opacity;
      out.push({ kind: 'svg', ...box, svg: s.outerHTML, clip: clipOf(el), name: el.getAttribute('aria-label') || 'icon', opacity: op });
      return;
    }
    if (bg || grad || sides.some(Boolean) || clips) {
      const item = { kind: clips ? 'frame' : 'rect', ...box, fill: bg, grad, radius, stroke: bc && sides.some(Boolean) ? bc : null, sides, clip: clipOf(el), name: (el.id ? '#' + el.id : '') || el.className && String(el.className).split(' ')[0] || tag, opacity: +cs.opacity };
      if (clips) { item.id = 'f' + out.length; ids.set(el, item.id); }
      out.push(item);
    }
    // a ::before marker with a ground (the folder dots of a tree), placed before the element's first text
    const pb = getComputedStyle(el, '::before');
    if (pb.content && pb.content !== 'none' && pb.position !== 'absolute' && pb.position !== 'fixed' && hex(pb.backgroundColor) && parseFloat(pb.width) > 0) {
      const tn = [...el.childNodes].find((n) => n.nodeType === 3 && n.textContent.trim());
      if (tn) { const rg = document.createRange(); rg.selectNodeContents(tn); const q = rg.getClientRects()[0];
        if (q) { const bw2 = parseFloat(pb.width), bh2 = parseFloat(pb.height); out.push({ kind: 'rect', x: q.left + scrollX - bw2 - (parseFloat(pb.marginRight) || 0), y: q.top + scrollY + (q.height - bh2) / 2, w: bw2, h: bh2, fill: hex(pb.backgroundColor), grad: null, radius: [0, 1, 2, 3].map(() => parseFloat(pb.borderTopLeftRadius) || 0), stroke: null, sides: [0, 0, 0, 0], clip: clipOf(el), name: 'marker', opacity: 1 }); } }
    }
    for (const n of el.childNodes) {
      if (n.nodeType === 3 && n.textContent.trim()) {
        const range = document.createRange(); range.selectNodeContents(n);
        const rects = [...range.getClientRects()].filter((q) => q.width > 0);
        if (!rects.length) continue;
        const l = Math.min(...rects.map((q) => q.left)), t = Math.min(...rects.map((q) => q.top)), rr = Math.max(...rects.map((q) => q.right)), b = Math.max(...rects.map((q) => q.bottom));
        const col = hex(cs.color) || { hex: '#000000', a: 1 };
        const lh = cs.lineHeight === 'normal' ? null : parseFloat(cs.lineHeight);
        const ls = cs.letterSpacing === 'normal' ? 0 : parseFloat(cs.letterSpacing);
        const text = n.textContent.replace(/\s+/g, ' ').trim();
        const cw = r.width - (parseFloat(cs.paddingLeft) || 0) - (parseFloat(cs.paddingRight) || 0);
        // Preserve the browser's line breaks as independently editable native text layers.
        // Native and browser font shaping can wrap a paragraph differently even with the same font.
        const lines = new Map();
        for (let k = 0; k < n.textContent.length; k++) {
          const cr = document.createRange(); cr.setStart(n, k); cr.setEnd(n, k + 1);
          const q = cr.getClientRects()[0]; if (!q || !q.width) continue;
          const key = Math.round(q.top * 2) / 2;
          const line = lines.get(key) || { text: '', left: q.left, top: q.top, right: q.right, bottom: q.bottom };
          line.text += n.textContent[k]; line.right = Math.max(line.right, q.right); line.bottom = Math.max(line.bottom, q.bottom);
          lines.set(key, line);
        }
        for (const line of lines.values()) {
          if (!line.text.trim()) continue;
          out.push({ kind: 'text', x: line.left + scrollX, y: line.top + scrollY, w: line.right - line.left, wrap: line.right - line.left, h: line.bottom - line.top, lines: 1, text: line.text.replace(/\s+/g, ' ').trim(),
            family: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(), style: weight(+cs.fontWeight) + (cs.fontStyle === 'italic' ? ' Italic' : ''),
            size: parseFloat(cs.fontSize), wght: +cs.fontWeight, wdth: parseFloat(cs.fontStretch) || 100, lh, ls, color: col, align: 'left',
            transform: cs.textTransform, decoration: cs.textDecorationLine.includes('underline') ? 'underline' : 'none', clip: clipOf(el) });
        }
      } else if (n.nodeType === 1) walk(n);
    }
  };
  walk(document.body);
  return { height: Math.max(document.documentElement.scrollHeight, document.body.scrollHeight), bg: getComputedStyle(document.body).backgroundColor, items: out };
}

const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
await send('Page.enable', {}, sessionId);
await send('Runtime.enable', {}, sessionId);
await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }, sessionId);

await rm(svgDir, { recursive: true, force: true });
await mkdir(svgDir, { recursive: true });
const fontManifest = JSON.parse(await readFile(path.join(path.dirname(rootDir), '.taste-skill/fonts/manifest.json'), 'utf8'));
const fonts = (fontManifest.find(f => f.id === name)?.paths || []).map(f => ({ command: 'text.loadFont', params: { path: f } }));
const cmds = [...fonts, { command: 'page.rename', params: { id: 1, name: `erme2.com / ${name} / desktop and mobile` } }];
let x0 = 0, svgN = 0;
const paint = (c) => c.hex + (c.a < 1 ? Math.round(c.a * 255).toString(16).padStart(2, '0') : '');
const fileOf = (src) => path.join(rootDir, decodeURIComponent(new URL(src).pathname));

for (const [w, h, label] of WIDTHS) {
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 640 }, sessionId);
  await send('Page.navigate', { url: base + pageRoute + 'index.html' }, sessionId);
  await sleep(4000);
  await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>1)', awaitPromise: true }, sessionId);
  // walk the page once so lazy images load, then back to the top
  await send('Runtime.evaluate', { expression: `(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0);await new Promise(r=>setTimeout(r,800))})()`, awaitPromise: true }, sessionId);
  const { result } = await send('Runtime.evaluate', { expression: `(${extract})()`, returnByValue: true }, sessionId);
  const page = result.value;
  const frame = `frame_${w}`;
  cmds.push({ command: 'node.create', params: { type: 'frame', parent: 1, x: x0, y: 0, width: w, height: Math.round(page.height), name: label, props: { fill: '#' + page.bg.match(/\d+/g).slice(0, 3).map(v => Number(v).toString(16).padStart(2, '0')).join(''), cornerRadius: 0, clip: true } }, as: frame });
  const origin = new Map([[null, { x: 0, y: 0, ref: frame }]]);
  for (const [i, it] of page.items.entries()) {
    const par = origin.get(it.clip) || origin.get(null);
    const X = Math.round((it.x - par.x) * 10) / 10, Y = Math.round((it.y - par.y) * 10) / 10, W = Math.max(1, Math.round(it.w * 10) / 10), H = Math.max(1, Math.round(it.h * 10) / 10);
    const parent = { $ref: par.ref }, as = `${w}_${i}`;
    if (it.kind === 'rect' || it.kind === 'frame') {
      const props = { effects: it.effects || [], cornerRadius: it.radius.every((v) => v === it.radius[0]) ? it.radius[0] : it.radius };
      if (it.grad) { const stops = [...it.grad.matchAll(/rgba?\([^)]+\)|#[0-9a-f]{3,8}/gi)].map((m) => m[0]); const toHex = (c) => { if (c.startsWith('#')) return c; const v = c.match(/[\d.]+/g).map(Number); return '#' + v.slice(0, 3).map((n) => Math.round(n).toString(16).padStart(2, '0')).join('') + (v.length > 3 && v[3] < 1 ? Math.round(v[3] * 255).toString(16).padStart(2, '0') : ''); }; if (stops.length >= 2) props.fills = [{ type: 'linearGradient', stops: stops.map(toHex) }]; else props.fill = it.fill ? paint(it.fill) : 'none'; }
      else props.fill = it.fill ? paint(it.fill) : 'none';
      if (it.stroke) { props.stroke = paint(it.stroke); if (it.sides.every((s) => s === it.sides[0])) { props.strokeWeight = it.sides[0]; props.strokeAlign = 'inside'; } else { props.strokeTopWeight = it.sides[0]; props.strokeRightWeight = it.sides[1]; props.strokeBottomWeight = it.sides[2]; props.strokeLeftWeight = it.sides[3]; } }
      if (it.kind === 'frame') props.clip = true;
      if (it.opacity < 1) props.opacity = it.opacity;
      cmds.push({ command: 'node.create', params: { type: it.kind === 'frame' ? 'frame' : 'rectangle', parent, x: X, y: Y, width: W, height: H, name: it.name, props }, as });
      if (it.kind === 'frame') origin.set(it.id, { x: it.x, y: it.y, ref: as });
    } else if (it.kind === 'text') {
      const text = it.transform === 'uppercase' ? it.text.toUpperCase() : it.text;
      const props = { fontFamily: it.family, fontStyle: it.style, fontSize: Math.round(it.size * 100) / 100, fill: it.color.hex, textAutoResize: it.lines > 1 ? 'height' : 'widthAndHeight', textAlign: it.align };
      if (it.lh) props.lineHeight = Math.round(it.lh * 10) / 10;
      if (it.wdth !== 100) props.fontVariations = { wght: it.wght, wdth: it.wdth };
      if (it.ls) props.letterSpacing = Math.round(it.ls * 100) / 100;
      if (it.color.a < 1) props.opacity = it.color.a;
      if (it.decoration === 'underline') props.textDecoration = 'underline';
      const params = { type: 'text', parent, x: X, y: Y, name: text.slice(0, 40), text, props };
      if (it.lines > 1) params.width = Math.ceil(Math.max(it.wrap || 0, W) + 1);
      cmds.push({ command: 'node.create', params, as });
    } else if (it.kind === 'img' && !fileOf(it.src).endsWith('.svg')) {
      cmds.push({ command: 'image.place', params: { path: fileOf(it.src), parent, x: X, y: Y, width: W, height: H, mode: it.fit === 'contain' ? 'fit' : 'fill', name: it.name }, as });
      if (it.effects?.length) cmds.push({ command: 'node.set', params: { ids: [{ $ref: as }], props: { effects: it.effects } } });
      if (it.opacity < 1) cmds.push({ command: 'node.set', params: { ids: [{ $ref: as }], props: { opacity: Math.round(it.opacity * 100) / 100 } } });
    } else if (it.kind === 'svg' || it.kind === 'img') {
      // SVG becomes an editable vector frame: import it on the page, move it into its parent, then size and place it
      let f;
      f = path.join(svgDir, `${w}-${++svgN}.svg`);
      if (it.kind === 'svg') await writeFile(f, it.svg);
      else { const src = await readFile(fileOf(it.src), 'utf8'); await writeFile(f, src.replace(/<svg\b([^>]*)>/, (m, a) => `<svg${a.replace(/\s(width|height)="[^"]*"/g, '')} width="${W}" height="${H}">`)); }
      cmds.push({ command: 'file.import', params: { path: f, x: 0, y: 0 }, as });
      cmds.push({ command: 'node.reparent', params: { ids: [{ $ref: as }], parent } });
      cmds.push({ command: 'node.set', params: { ids: [{ $ref: as }], props: { x: X, y: Y, width: W, height: H, name: it.name, ...(it.opacity < 1 ? { opacity: Math.round(it.opacity * 100) / 100 } : {}) } } });
    }
  }
  x0 += w + 160;
  console.error(`${label}: ${page.items.length} layers, ${Math.round(page.height)}px tall`);
}

cmds.push({ command: 'file.export', params: { ids: [{ $ref: 'frame_1440' }], format: 'png', path: path.join(outputDir, 'figcraft-desktop.png') } });
cmds.push({ command: 'file.export', params: { ids: [{ $ref: 'frame_390' }], format: 'png', path: path.join(outputDir, 'figcraft-mobile.png') } });
cmds.push({ command: 'text.missingFonts', params: {} });
const outFile = path.join(outputDir, `${name}.commands.json`);
await writeFile(outFile, JSON.stringify(cmds, null, 1));
console.error(`wrote ${outFile} (${cmds.length} commands)`);
ws.close(); chrome.kill(); server.close();
await rm(profile, { recursive: true, force: true }).catch(() => {});
