/* Front page animation: the client's question, the raw data, and the answer.
   The logo, where the intro lands (#node), carries a line through the noise. A clear trend stays behind it, the logo
   turns into the answer, and the range the answer points at lights up. Then it starts again.
   Drawn in a 480 x 224 box; t in seconds. Moves only while on screen, and never for people who ask for less motion. */
{
  const cv = document.querySelector("#hero"), g = cv.getContext("2d"), root = document.documentElement;
  const { ask, reply } = cv.dataset, still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const ROYAL = "#0047CC", EMBER = "#F28A1E", NOISE = "#7FA3E8", INK = "#0B1B3F", W = 480, H = 224;
  const LENGTH = 10.6, AGAIN = 1.25, DONE = 7.5;                       // one round; where the next one starts; the finished picture
  const clamp = x => Math.max(0, Math.min(1, x)), mix = (a, b, k) => a + (b - a) * k, seg = (a, b, t) => clamp((t - a) / (b - a));
  const ease = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const col = (a, b, k) => { const p = rgb(a), q = rgb(b); return `rgb(${p.map((v, i) => Math.round(mix(v, q[i], k)))})`; };

  // the logo, same drawing and same size in its disc as in intro.js
  const MARK = new Path2D("M28 40V120M28 72C28 52 42 40 60 40C78 40 92 52 92 72V156M188 4V120");
  MARK.moveTo(188, 80); MARK.ellipse(156, 80, 32, 31, 0, 0, Math.PI * 2);

  const TREND = [[14, 194], [88, 164], [162, 178], [236, 134], [310, 146], [384, 106], [456, 82]], [A, B] = TREND.slice(-2), TAG = [(A[0] + B[0]) / 2, 34];
  const START = [40, 112, 34];                                         // #node in build_site.py
  const at = x => { let i = 0; while (i < 5 && x > TREND[i + 1][0]) i++; const [a, b] = [TREND[i], TREND[i + 1]]; return mix(a[1], b[1], clamp((x - a[0]) / (b[0] - a[0]))); };
  let seed = 4242; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  const dots = Array.from({ length: 120 }, (_, i) => ({ x: 8 + (i + rnd()) / 120 * 464, y: 10 + rnd() * 204, r: 2.4 + rnd() * 3.4, p: rnd() * 7, s: .7 + rnd() }));

  const alpha = (a, f) => { if (a <= 0) return; g.save(); g.globalAlpha = a; f(); g.restore(); };
  const dot = (x, y, r, c, a = 1) => r > 0 && alpha(a, () => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); });
  const box = (x, y, w, h, r, c) => { g.fillStyle = c; g.beginPath(); g.roundRect ? g.roundRect(x, y, w, h, r) : g.rect(x, y, w, h); g.fill(); };
  const stroke = (c, w, pts) => { g.strokeStyle = c; g.lineWidth = w; g.lineJoin = g.lineCap = "round"; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); };
  const text = (s, x, y, size) => { g.font = `700 ${size}px Manrope, Arial, sans-serif`; g.textBaseline = "middle"; g.fillStyle = INK; g.fillText(s, x, y); };
  const wide = (s, size) => { g.font = `700 ${size}px Manrope, Arial, sans-serif`; return g.measureText(s).width; };
  const logo = (x, y, r, c = ROYAL, ink = 1) => {
    if (r <= .5) return; dot(x, y, r, c); const s = r * 2 * 48 / 84 / 178;
    alpha(ink, () => { g.translate(x - 89 * s, y - 76 * s); g.scale(s, s); g.translate(-19, -4); g.lineWidth = 18; g.lineJoin = "round"; g.strokeStyle = "#fff"; g.stroke(MARK); });
  };

  const draw = t => {
    const sx = mix(START[0], 438, ease(seg(1.3, 4.5, t))), wipe = t < 1.3 ? -80 : mix(-10, W + 80, ease(seg(1.3, 4.9, t)));
    const turn = ease(seg(4.5, 5.1, t)), said = ease(seg(5, 5.6, t)), lit = ease(seg(5.1, 5.9, t)), away = ease(seg(9.2, 10.2, t)), left = 1 - clamp(away * 3);
    const born = seg(.35, 1.1, t), clock = t > 7 ? t - LENGTH + AGAIN : t;
    // the range behind the last two points
    alpha(left, () => lit && box(mix(TAG[0], A[0] - 12, Math.min(1, lit * 2)), TAG[1], (B[0] - A[0] + 24) * Math.min(1, lit * 2), (H - 6 - TAG[1]) * lit, 14, "#FEF1E2"));
    for (const d of dots) {
      const k = ease((wipe - d.x) / 60) * (1 - away), b = away ? 1 : ease(clamp(born * 1.6 - d.x / W * .6));
      const x = d.x + Math.sin(clock * d.s * 1.6 + d.p) * 5, y = d.y + Math.cos(clock * d.s * 1.9 + d.p) * 6;
      dot(mix(x, Math.min(d.x, B[0]), k), mix(y, at(d.x), k), mix(d.r, 1.5, k) * b, col(NOISE, ROYAL, k), mix(.85, 1, k) * (d.x > A[0] - 4 ? 1 - lit * (1 - away) : 1));
    }
    const end = Math.min(wipe - 40, B[0]);
    if (end > TREND[0][0]) alpha(left, () => {
      stroke(ROYAL, 4, [...TREND.filter(p => p[0] < end), [end, at(end)]]);
      if (lit) stroke(col(ROYAL, EMBER, lit), mix(4, 7, lit), [A, B]);
      TREND.forEach((p, i) => dot(...p, 6.5 * ease((wipe - p[0] - 34) / 36) + (i > 4 ? 2 * lit : 0), i > 4 ? col(ROYAL, EMBER, lit) : ROYAL));
    });
    const bar = t > 7 ? ease(seg(10.1, 10.6, t)) : ease(seg(.7, 1.2, t)) * (1 - turn), bx = t > 7 ? START[0] : sx;
    if (bar) { g.lineCap = "butt"; g.strokeStyle = ROYAL; g.lineWidth = 2.5; g.beginPath(); g.moveTo(bx, H / 2 * (1 - bar)); g.lineTo(bx, H / 2 * (1 + bar)); g.stroke(); }
    // the question is typed while the data is still a mess
    const q = seg(AGAIN, 2.3, t), qw = wide(ask, 21) + 32;
    alpha(left * clamp(q * 5), () => { box(-4, 8, qw + 8, 48, 24, "#fff"); box(0, 12, qw, 40, [20, 20, 20, 6], "#E8F0FD"); text(ask.slice(0, Math.round(ask.length * seg(.2, 1, q))), 16, 33, 21); });
    if (t > 7) logo(...START.slice(0, 2), START[2] * ease(seg(9.9, 10.6, t)));
    // the logo turns into the answer
    if (!said) logo(mix(sx, TAG[0], turn), mix(START[1], TAG[1], turn), mix(START[2], 21, turn), col(ROYAL, EMBER, turn), 1 - turn);
    else alpha(left, () => { const full = wide(reply, 23), w = mix(42, full + 34, said); box(TAG[0] - w / 2, TAG[1] - 21, w, 42, 21, EMBER); alpha(left * seg(.35, 1, said), () => text(reply, TAG[0] - full / 2, TAG[1] + 1.5, 23)); });
  };
  const paint = t => {
    const s = cv.clientWidth * Math.min(devicePixelRatio || 1, 3) / W; if (!s) return;
    if (cv.width !== Math.round(W * s)) { cv.width = Math.round(W * s); cv.height = Math.round(H * s); }
    g.setTransform(s, 0, 0, s, 0, 0); g.clearRect(0, 0, W, H); draw(t);
  };

  let t0 = 0, id = 0, seen = true;
  const tick = now => { t0 ||= now; const t = (now - t0) / 1000; paint(t < LENGTH ? t : AGAIN + (t - LENGTH) % (LENGTH - AGAIN)); id = requestAnimationFrame(tick); };
  const stop = () => { cancelAnimationFrame(id); id = 0; };
  const start = () => { stop(); t0 = 0; if (seen) id = requestAnimationFrame(tick); };
  window.etadataHero = { seek(t) { stop(); paint(t); }, LENGTH, AGAIN };                    // for checking single moments
  if (still) { const show = () => paint(DONE); show(); addEventListener("resize", show); document.fonts?.load("700 23px Manrope").then(show, () => {}); }
  else {
    // the intro plays on top: wait with the logo in place until it has landed
    addEventListener("intro-start", () => { stop(); paint(0); });
    addEventListener("intro-end", start);
    new IntersectionObserver(([e]) => { if (e.isIntersecting === seen) return; seen = e.isIntersecting; if (seen && !document.querySelector("#intro")) start(); else stop(); }).observe(cv);
    paint(0);
    if (!root.classList.contains("intro")) start(); else setTimeout(() => { if (!id && !document.querySelector("#intro")) start(); }, 3200);
  }
}
