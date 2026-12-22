/* Services page: fill the steps from raw data to decision, and switch between the two examples on a phone. */
{
  const steps = [...document.querySelectorAll(".steps li")];
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (steps.length) {
    if (still || !("IntersectionObserver" in window)) steps.forEach(li => li.classList.add("on"));
    else {
      // on a phone each step fills as it scrolls into view; side by side they fill one after the other
      const seen = new IntersectionObserver(list => list.forEach(e => {
        if (!e.isIntersecting) return;
        const wait = innerWidth < 700 ? 0 : 250 + steps.indexOf(e.target) * 380;
        setTimeout(() => e.target.classList.add("on"), wait);
        seen.unobserve(e.target);
      }), { rootMargin: "0px 0px -22% 0px" });
      steps.forEach(li => seen.observe(li));
    }
  }
  const buttons = [...document.querySelectorAll(".switch button")], cases = document.querySelectorAll(".case");
  buttons.forEach((b, i) => b.addEventListener("click", () => buttons.forEach((c, k) => {
    c.setAttribute("aria-pressed", k === i);
    cases[k].classList.toggle("off", k !== i);
  })));
}
