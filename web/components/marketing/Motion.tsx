"use client";
/**
 * The page's motion, in one place and without libraries:
 * scroll reveals for [data-reveal], magnetic pull on [data-magnetic], and the step tracker for [data-step].
 * Everything is off for reduced motion and coarse pointers where it would get in the way.
 */
import { useEffect } from "react";

export default function Motion() {
  useEffect(() => {
    const root = document.documentElement;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    root.classList.add("rl-js");

    // scroll reveals
    const reveal = new IntersectionObserver(
      (entries) => {
        for (const e of entries)
          if (e.isIntersecting) {
            e.target.classList.add("is-in");
            reveal.unobserve(e.target);
          }
      },
      { rootMargin: "0px 0px -12% 0px", threshold: 0.08 },
    );
    document.querySelectorAll("[data-reveal]").forEach((el) => (reduced ? el.classList.add("is-in") : reveal.observe(el)));

    // sticky steps: the step nearest the middle of the screen is the active one
    const tracker = document.querySelector<HTMLElement>("[data-steps]");
    const steps = Array.from(document.querySelectorAll<HTMLElement>("[data-step]"));
    const stepObs = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (!e.isIntersecting || !tracker) continue;
          const n = Number((e.target as HTMLElement).dataset.step);
          tracker.style.setProperty("--step", String(n));
          tracker.dataset.active = String(n);
          steps.forEach((s) => s.classList.toggle("is-active", Number(s.dataset.step) === n));
        }
      },
      { rootMargin: "-45% 0px -45% 0px" },
    );
    steps.forEach((s) => stepObs.observe(s));

    // magnetic buttons, fine pointers only
    const cleanups: (() => void)[] = [];
    if (!reduced && window.matchMedia("(pointer: fine)").matches) {
      document.querySelectorAll<HTMLElement>("[data-magnetic]").forEach((el) => {
        let frame = 0;
        const move = (ev: PointerEvent) => {
          const r = el.getBoundingClientRect();
          const dx = ev.clientX - (r.left + r.width / 2);
          const dy = ev.clientY - (r.top + r.height / 2);
          cancelAnimationFrame(frame);
          frame = requestAnimationFrame(() => {
            el.style.transform = `translate3d(${dx * 0.22}px, ${dy * 0.32}px, 0)`;
          });
        };
        const leave = () => {
          cancelAnimationFrame(frame);
          el.style.transform = "";
        };
        el.addEventListener("pointermove", move);
        el.addEventListener("pointerleave", leave);
        cleanups.push(() => {
          el.removeEventListener("pointermove", move);
          el.removeEventListener("pointerleave", leave);
        });
      });
    }
    return () => {
      reveal.disconnect();
      stepObs.disconnect();
      cleanups.forEach((c) => c());
    };
  }, []);
  return null;
}
