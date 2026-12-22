/* Services page: play the four steps, and switch between the two examples on a phone. */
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

  const buttons = [...document.querySelectorAll(".switch button")], cases = document.querySelectorAll(".case");
  buttons.forEach((b, i) => b.addEventListener("click", () => buttons.forEach((c, k) => {
    c.setAttribute("aria-pressed", k === i);
    cases[k].classList.toggle("off", k !== i);
  })));
}
