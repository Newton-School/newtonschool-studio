"use client";

import { useLayoutEffect } from "react";

export function ScrollToTop() {
  useLayoutEffect(() => {
    // Links to a section, such as #decision-1, should open there.
    const id = window.location.hash.slice(1);
    const target = id ? document.getElementById(id) : null;
    const scroll = () => {
      if (target) target.scrollIntoView({ block: "start", behavior: "auto" });
      else window.scrollTo({ top: 0, left: 0, behavior: "auto" });
    };
    scroll();
    const frame = window.requestAnimationFrame(scroll);
    if (!target) return () => window.cancelAnimationFrame(frame);

    // Diagrams load later and push the section down, so keep it in place until they settle or the reader moves.
    const observer = new ResizeObserver(scroll);
    observer.observe(document.body);
    const stop = () => observer.disconnect();
    const timer = window.setTimeout(stop, 4000);
    const events = ["wheel", "touchstart", "keydown", "pointerdown"] as const;
    events.forEach((name) => window.addEventListener(name, stop, { once: true, passive: true }));
    return () => {
      window.cancelAnimationFrame(frame);
      window.clearTimeout(timer);
      stop();
      events.forEach((name) => window.removeEventListener(name, stop));
    };
  }, []);

  return null;
}
