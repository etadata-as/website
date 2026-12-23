/* Front page intro, two seconds: dots run along straight lines and form the ηd mark, "Efficient data." is typed,
   and the blue draws back to the page underneath. It measures where the panel, the headline and the ηd node are,
   so it lands correctly on every screen size.
   Plays on the first visit. To see it again: click the logo on the front page, or open index.html#intro.
   A click or tap skips it. Not shown to people who have asked for less motion. */
{
const LENGTH = 2, TYPE = [.92, 1.40], GO = [1.58, 2];                       // seconds
const root = document.documentElement, $ = s => document.querySelector(s);
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const clamp = x => Math.min(1, Math.max(0, x)), mix = (a, b, k) => a + (b - a) * k, seg = (a, b, t) => clamp((t - a) / (b - a));
const io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, out = x => 1 - Math.pow(1 - x, 3);

// the logo, same drawing as in build_site.py
const MARK = new Path2D("M28 40V120M28 72C28 52 42 40 60 40C78 40 92 52 92 72V156M188 4V120");
MARK.moveTo(188, 80); MARK.ellipse(156, 80, 32, 31, 0, 0, Math.PI * 2);
const MW = 178, MH = 152, MX = 19, MY = 4;                                   // its outer box

let cv, g, W, H, D, m, tx, home, words, seed, run = 0;
const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
const setFont = f => { g.font = `700 ${f}px Manrope, Arial, sans-serif`; g.textBaseline = "alphabetic"; if ("letterSpacing" in g) g.letterSpacing = -.035 * f + "px"; };
const width = (s, f) => { setFont(f); return g.measureText(s).width; };

function build() {
  const dpr = Math.min(devicePixelRatio || 1, 2), h1 = $("h1"), text = h1.textContent.trim(), cut = text.indexOf(" ") + 1;
  W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); seed = 11;
  // where things are on the page underneath
  const f1 = parseFloat(getComputedStyle(h1).fontSize), node = $("#node").getBoundingClientRect(), panel = $(".panel").getBoundingClientRect();
  setFont(f1);
  const fm = g.measureText("E"), up = (fm.fontBoundingBoxAscent || f1) / ((fm.fontBoundingBoxAscent || f1) + (fm.fontBoundingBoxDescent || f1 * .3));
  const place = (from, to) => { const r = document.createRange(); r.setStart(h1.firstChild, from); r.setEnd(h1.firstChild, to); const b = r.getClientRects()[0]; return { x: b.left, y: b.top + b.height * up }; };
  words = [text.slice(0, cut), text.slice(cut)];
  const a = place(0, cut - 1), b = place(cut, text.length);
  home = { f: f1, x: a.x, y: a.y, dx: b.x - a.x, dy: b.y - a.y, w: panel.right, h: panel.bottom, cx: node.left + node.width / 2, cy: node.top + node.height / 2, cr: node.width / 2, side: panel.right < W - 2 };
  // the mark and the headline in the middle of the screen
  const w = Math.min(W * .5, H * .36, 380), s = w / MW, h = MH * s, f = Math.min(84, H * .11, W * .8 / (width(text, 100) / 100)), gap = f * 1.42, top = (H - h - gap) / 2;
  m = { x: W / 2, y: top + h / 2, s }; tx = { f, x: (W - width(text, f)) / 2, y: top + h + gap, second: width(words[0], f) };
  // one dot for every spot in the mark
  const step = 6 * s * (w < 230 ? 1.15 : 1), P = [];
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.lineWidth = 18;
  for (let y = step * .5; y < h; y += step) for (let x = step * .5; x < w; x += step) if (g.isPointInStroke(MARK, MX + x / s, MY + y / s)) P.push([m.x - w / 2 + x, m.y - h / 2 + y]);
  g.restore();
  P.forEach(p => p.o = p[0] / w + rnd() * .5); P.sort((p, q) => p.o - q.o);
  const from = P.map(() => [(rnd() * 1.1 - .05) * W, (rnd() * 1.1 - .05) * H]).sort((p, q) => p[0] - q[0]);
  D = P.map(([X, Y], i) => { const [x, y] = from[i]; return { x, y, X, Y, r0: (1.3 + rnd() ** 2.4 * 5.2) * (W < 700 ? .8 : 1), r1: step * .42, a: .45 + rnd() * .55, line: rnd() < .34, at: .04 + Math.hypot((x - X) / W, (y - Y) / H) * .16 + rnd() * .14, p: rnd() * 6.28 }; });
}

function draw(t) {
  const raw = seg(...GO, t), go = io(raw), solid = seg(.80, .95, t);
  const x = mix(m.x, home.cx, go), y = mix(m.y, home.cy, go), s = mix(m.s, home.cr * 2 * 48 / 84 / MW, go), pw = mix(W, home.w, go), ph = mix(H, Math.min(H, home.h), go);
  g.fillStyle = "#fff"; g.fillRect(0, 0, W, H);
  if (go > 0) { g.fillStyle = "#0047CC"; g.beginPath(); g.arc(x, y, mix(m.s * MW * .75, home.cr, go), 0, 7); g.fill(); }
  g.save(); g.beginPath(); g.rect(0, 0, pw, ph); g.clip();
  const l = g.createLinearGradient(0, 0, ph * .17, ph); l.addColorStop(0, "#0A57E6"); l.addColorStop(.5, "#0047CC"); l.addColorStop(1, "#0036A8");
  g.fillStyle = l; g.fillRect(0, 0, W, H); g.lineCap = "round";
  if (solid < 1) for (const d of D) {
    const u = seg(d.at, d.at + .52, t), e = u * u * (3 - 2 * u), w = Math.sin(t * 3 + d.p) * 4 * (1 - e), px = mix(d.x, d.X, e), py = mix(d.y, d.Y, e);
    if (u > 0 && u < 1) {
      const b = Math.max(0, e - (d.line ? .6 : .16)); g.beginPath(); g.moveTo(mix(d.x, d.X, b), mix(d.y, d.Y, b)); g.lineTo(px, py);
      g.strokeStyle = `rgba(255,255,255,${(d.line ? .36 : .18) * (1 - seg(.85, 1, u))})`; g.lineWidth = d.line ? 1.3 : d.r0 * .7; g.stroke();
    }
    g.globalAlpha = mix(d.a, 1, e) * (1 - solid ** 3); g.fillStyle = "#fff"; g.beginPath(); g.arc(px, py + w, mix(d.r0, d.r1, e), 0, 7); g.fill(); g.globalAlpha = 1;
  }
  // the headline: typed, then moved to its place. Under a blue header it would cross the mark, so there it fades over instead
  const all = words[0] + words[1], n = t >= TYPE[1] ? all.length : Math.floor(seg(...TYPE, t) * all.length + .001);
  const hop = !home.side && raw > 0, k = hop ? (raw < .42 ? 0 : 1) : go, f = mix(tx.f, home.f, k);
  if (hop) g.globalAlpha = raw < .42 ? 1 - seg(0, .28, raw) : seg(.55, 1, raw);
  const hx = mix(tx.x, home.x, k), hy = mix(tx.y, home.y, k), two = tx.second * f / tx.f;
  setFont(f); g.fillStyle = "#fff"; g.fillText(words[0].slice(0, n), hx, hy);
  if (n > words[0].length) g.fillText(words[1].slice(0, n - words[0].length), hx + (hop ? (k ? home.dx : tx.second) : mix(two, home.dx, io(seg(.3, 1, raw)))), hy + home.dy * (hop ? k : out(seg(0, .4, raw))));
  g.globalAlpha = 1;
  if (t > TYPE[0] - .08 && raw <= 0) g.fillRect(tx.x + width(all.slice(0, n), tx.f) + tx.f * (n ? .07 : 0), tx.y - tx.f * .76, Math.max(2, tx.f * .055), tx.f * .92);
  g.restore();
  if (solid > 0) { g.save(); g.globalAlpha = solid; g.translate(x - MW * s / 2, y - MH * s / 2); g.scale(s, s); g.translate(-MX, -MY); g.lineCap = "butt"; g.lineJoin = "round"; g.lineWidth = 18; g.strokeStyle = "#fff"; g.stroke(MARK); g.restore(); }
}

function end() { const c = cv; run++; root.classList.remove("intro"); if (!c) return; cv = null; dispatchEvent(new Event("intro-end")); c.classList.add("off"); setTimeout(() => c.remove(), 300); }
function open() { if (cv) cv.remove(); scrollTo(0, 0); cv = document.createElement("canvas"); cv.id = "intro"; cv.setAttribute("aria-hidden", "true"); cv.onclick = end; g = cv.getContext("2d"); document.body.append(cv); build(); }
function play() {
  try { localStorage.setItem("etadata-intro", "1"); } catch {}
  open(); draw(0); dispatchEvent(new Event("intro-start")); root.classList.remove("intro");
  const me = ++run; let t0 = 0;
  const tick = now => { if (me !== run) return; t0 ||= now; const t = Math.max(0, (now - t0) / 1000 - .2); draw(Math.min(t, LENGTH)); t < LENGTH + .05 ? requestAnimationFrame(tick) : end(); };
  requestAnimationFrame(tick);
}
addEventListener("resize", () => { if (cv && innerWidth !== W) end(); });
if (!still) $(".logo").addEventListener("click", e => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); play(); });
window.etadataIntro = { seek(t) { run++; root.classList.remove("intro"); open(); draw(t); }, end };
if (root.classList.contains("intro")) {
  const font = document.fonts ? document.fonts.load("700 40px Manrope") : Promise.resolve();
  Promise.race([font, new Promise(r => setTimeout(r, 1500))]).catch(() => {}).then(() => { try { play(); } catch { end(); } });
}
}
