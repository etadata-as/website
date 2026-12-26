/* Services page: play the four steps.
   About page: play the conversation. Everything moves only while it is on screen, and never for people who ask for less motion. */
{
  const box = document.querySelector(".steps"), still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (box) {
    const items = [...box.children], raw = items[0], first = items[1];
    // milliseconds on raw data, steps 1-4, and the decision (with a pause to look) before it starts again
    const TIMES = [1000, 1750, 1750, 1750, 1750, 3600], TRANSFER = 1000;
    let run = 0, timer = 0;
    const show = now => items.forEach((li, k) => { li.classList.toggle("on", k <= now); li.classList.toggle("now", k === now); });

    // twelve dots leave the raw data along straight lines and land in step 1
    const transfer = (me, done) => {
      const cv = document.createElement("canvas"), g = cv.getContext("2d"), b = box.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2);
      cv.width = b.width * dpr; cv.height = b.height * dpr; g.scale(dpr, dpr);
      const at = c => { const r = c.getBoundingClientRect(); return { x: r.left + r.width / 2 - b.left, y: r.top + r.height / 2 - b.top, r: r.width / 2 }; };
      const all = [...raw.querySelectorAll("circle")].filter(c => c.getBoundingClientRect().width), to = [...first.querySelectorAll("circle")].map(at);
      const from = to.map((_, i) => all[Math.floor(i * all.length / to.length)]).map(c => ({ c, ...at(c) }));
      box.append(cv);
      const start = performance.now(), wait = i => i * 28, trip = TRANSFER - 12 * 28;
      const frame = now => {
        if (me !== run) return cv.remove();
        const t = now - start; g.clearRect(0, 0, b.width, b.height); g.strokeStyle = g.fillStyle = "#0047CC"; g.lineWidth = 1.5;
        from.forEach((a, i) => {
          const u = Math.min(1, Math.max(0, (t - wait(i)) / trip)), e = u * u * (3 - 2 * u), z = to[i], tail = Math.max(0, e - .4);
          if (u <= 0) return;
          a.c.classList.add("away");
          const p = k => [a.x + (z.x - a.x) * k, a.y + (z.y - a.y) * k];
          g.globalAlpha = .4 * (1 - u ** 4); g.beginPath(); g.moveTo(...p(tail)); g.lineTo(...p(e)); g.stroke();
          g.globalAlpha = 1; g.beginPath(); g.arc(...p(e), a.r + (z.r - a.r) * e, 0, 7); g.fill();
        });
        if (t < TRANSFER) return requestAnimationFrame(frame);
        first.classList.add("landed"); cv.remove(); first.offsetWidth;
        from.forEach(a => a.c.classList.remove("away"));
        done();
      };
      requestAnimationFrame(frame);
    };

    const step = (k, me) => {
      if (me !== run) return;
      if (k === 0) { first.classList.remove("landed"); box.querySelectorAll(".away").forEach(c => c.classList.remove("away")); }
      show(k);
      timer = setTimeout(() => k === 0 ? transfer(me, () => step(1, me)) : step((k + 1) % items.length, me), TIMES[k]);
    };
    const stop = () => { run++; clearTimeout(timer); };
    if (still || !("IntersectionObserver" in window)) items.forEach(li => li.classList.add("on"));
    else {
      box.classList.add("run");
      // only while it is on screen
      new IntersectionObserver(([e]) => { stop(); if (e.isIntersecting) step(0, run); }, { threshold: .35 }).observe(box);
      let w = innerWidth; addEventListener("resize", () => { if (innerWidth !== w) { w = innerWidth; stop(); step(0, run); } });
    }
  }
}

{
  const chat = document.querySelector(".chat"), still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (chat) {
    const messages = [...chat.children], data = messages[2], cv = data.querySelector("canvas"), g = cv.getContext("2d");
    const mix = (a, b, k) => a + (b - a) * k, ease = x => (x = Math.min(1, Math.max(0, x)), x * x * (3 - 2 * x)), NEVER = 1e9;
    let W, H, U, pieces, run = 0, tidy = NEVER, aim = NEVER;       // when the data is put in rows, and when it points to the answer

    // the client's data: 27 notes, tables and numbers, each with a messy place, a place in a row and a place in the arrow
    const build = () => {
      const dpr = Math.min(devicePixelRatio || 1, 2), arrow = [];
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); U = Math.min(W / 335, H / 165);
      let seed = 3; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
      for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) arrow.push([-118 + c * 25, (r - 1) * 23]);
      [5, 4, 2, 1].forEach((n, c) => { for (let k = 0; k < n; k++) arrow.push([12 + c * 25, (k - (n - 1) / 2) * 25]); });
      pieces = arrow.map(([ax, ay], i) => ({
        kind: i % 3, wait: rnd() * 250, turn: rnd() * 6.28, sway: rnd() * 6.28, x0: 14 + rnd() * (W - 28), y0: 14 + rnd() * (H - 28),
        x1: W / 2 + (Math.floor(i / 3) - 4) * Math.min(32 * U, (W - 40) / 9), y1: H / 2 + (i % 3 - 1) * 42 * U, x2: W / 2 + ax * U, y2: H / 2 + ay * U }));
    };
    const draw = now => {
      const t = now / 1000; g.clearRect(0, 0, W, H);
      for (const p of pieces) {
        const a = ease((now - tidy - p.wait) / 900), b = ease((now - aim - p.wait) / 900), shape = 1 - b;
        g.save();
        g.translate(mix(mix(p.x0 + Math.sin(t * 1.1 + p.sway) * 6, p.x1, a), p.x2, b), mix(mix(p.y0 + Math.cos(t * 1.3 + p.sway) * 6, p.y1, a), p.y2, b));
        g.rotate((p.turn + Math.sin(t * .6 + p.sway) * .5) * (1 - a)); g.scale(U, U); g.globalAlpha = mix(.75, 1, a); g.fillStyle = "#fff"; g.beginPath();
        if (p.kind === 0) g.roundRect(-9, -9, 18, 18, mix(9, 3.5, shape));
        else if (p.kind === 1) g.roundRect(-9, mix(-9, -5, shape), 18, mix(18, 10, shape), mix(9, 5, shape));
        else g.arc(0, 0, mix(9, 7.5, shape), 0, 7);
        g.fill();
        if (p.kind === 0 && shape > .6) {                          // lines of text on the notes
          g.strokeStyle = "#0047CC"; g.lineWidth = 1.8; g.globalAlpha *= (shape - .6) / .4; g.beginPath();
          for (const [y, x] of [[-3, 5], [1, 5], [5, 2]]) { g.moveTo(-5, y); g.lineTo(x, y); }
          g.stroke();
        }
        g.restore();
      }
      const k = ease((now - aim - 950) / 450);
      if (k > 0) { g.fillStyle = "#F28A1E"; g.beginPath(); g.arc(W / 2 + 120 * U, H / 2, 12.5 * U * k, 0, 7); g.fill(); }
    };

    const wait = ms => new Promise(done => setTimeout(done, ms));
    const play = async me => {
      while (me === run) {
        messages.forEach(m => m.classList.remove("on", "writing"));
        await wait(350); tidy = aim = NEVER; await wait(150);
        for (const [i, m] of messages.entries()) {
          if (me !== run) return;
          m.classList.add("on");
          if (m.classList.contains("us")) {
            m.classList.add("writing"); if (i === 3) tidy = performance.now() + 200;
            await wait(i === 3 ? 1300 : 850); if (me !== run) return;
            m.classList.remove("writing"); await wait(i === 3 ? 1300 : 1100);
          } else {
            if (i === 4) aim = performance.now() + 450;
            await wait([1000, 0, 1700, 0, 2200][i]);
          }
        }
        await wait(5500);
      }
    };
    const paint = me => { const frame = now => { if (me !== run) return; draw(now); requestAnimationFrame(frame); }; requestAnimationFrame(frame); };

    build();
    if (still || !("IntersectionObserver" in window)) { tidy = aim = 0; draw(9e5); addEventListener("resize", () => { build(); draw(9e5); }); }
    else {
      chat.classList.add("run", "start"); chat.offsetWidth; chat.classList.remove("start");   // start empty, without fading out first
      addEventListener("resize", build);
      new IntersectionObserver(([e]) => { run++; if (e.isIntersecting) { paint(run); play(run); } }, { threshold: .3 }).observe(chat);
    }
  }
}

/* On a computer, the email and phone links copy the address or number and say so.
   Phones keep the normal behaviour: they open the mail app or the dialler. */
{
  const computer = matchMedia("(hover: hover) and (pointer: fine)"), no = document.documentElement.lang === "no";
  const say = { mailto: no ? "E-postadressen er kopiert" : "Email address copied", tel: no ? "Telefonnummeret er kopiert" : "Phone number copied" };
  let note, hide = 0;
  const toast = text => {
    if (!note) { note = document.createElement("p"); note.className = "toast"; note.setAttribute("role", "status"); document.body.append(note); }
    note.textContent = text; note.classList.add("on"); clearTimeout(hide); hide = setTimeout(() => note.classList.remove("on"), 2200);
  };
  // the classic way first (works inside a click everywhere), then the newer clipboard API
  const old = text => { const t = document.createElement("textarea"); t.value = text; t.setAttribute("readonly", ""); t.style.cssText = "position:fixed;top:0;opacity:0"; document.body.append(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch (e) {} t.remove(); return ok; };
  const copy = text => old(text) ? Promise.resolve() : navigator.clipboard ? Promise.race([navigator.clipboard.writeText(text), new Promise((_, no) => setTimeout(no, 800))]) : Promise.reject();
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="mailto:"], a[href^="tel:"]');
    if (!a || !computer.matches) return;
    e.preventDefault();
    const [kind, value] = a.getAttribute("href").split(":");
    const text = decodeURIComponent(value);
    copy(text).then(() => toast(say[kind]), () => toast(text));   // if copying is blocked, at least show it
  });
}
