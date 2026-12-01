"use client";

import { useEffect, useId, useRef, useState } from "react";

const PHONE = "(max-width: 760px)";
// Below this share of its natural size, a diagram's labels are hard to read.
const READABLE_SCALE = 0.8;

const widthOf = (svg: string) => Number(svg.match(/viewBox="\S+ \S+ (\S+) \S+"/)?.[1] ?? 0);

/** Turns a horizontal flowchart vertical, or the reverse. Other diagram types return null. */
function turnFlowchart(chart: string) {
  const header = /^(\s*(?:flowchart|graph)\s+)(LR|RL|TB|TD|BT)\b/m;
  if (!header.test(chart)) return null;
  return chart.replace(header, (_, start: string, direction: string) => start + (direction === "LR" || direction === "RL" ? "TB" : "LR"));
}

export function MermaidDiagram({ chart }: { chart: string }) {
  const reactId = useId();
  const boxRef = useRef<HTMLDivElement>(null);
  const dialogRef = useRef<HTMLDialogElement>(null);
  const panRef = useRef<HTMLDivElement>(null);
  const [svg, setSvg] = useState("");
  const [error, setError] = useState("");
  const [theme, setTheme] = useState<"default" | "dark">("default");
  const [phone, setPhone] = useState(false);
  const [small, setSmall] = useState(false);
  const [expanded, setExpanded] = useState(false);
  const width = widthOf(svg);

  useEffect(() => {
    const root = document.documentElement;
    const updateTheme = () => setTheme(root.dataset.theme === "dark" ? "dark" : "default");
    updateTheme();
    const observer = new MutationObserver(updateTheme);
    observer.observe(root, { attributes: true, attributeFilter: ["data-theme"] });
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const query = window.matchMedia(PHONE);
    const update = () => setPhone(query.matches);
    update();
    query.addEventListener("change", update);
    return () => query.removeEventListener("change", update);
  }, []);

  useEffect(() => {
    let active = true;
    const render = async () => {
      try {
        const mermaid = (await import("mermaid")).default;
        mermaid.initialize({
          startOnLoad: false,
          theme,
          securityLevel: "strict",
          fontFamily: '"Mona Sans", Inter, sans-serif',
        });
        const id = `mermaid-${reactId.replace(/[^a-zA-Z0-9]/g, "")}-${theme}`;
        let result = (await mermaid.render(id, chart)).svg;
        // On phones, use whichever flowchart direction is narrower.
        const turned = window.matchMedia(PHONE).matches ? turnFlowchart(chart) : null;
        if (turned && active) {
          const other = (await mermaid.render(`${id}-turned`, turned)).svg;
          if (widthOf(other) < widthOf(result)) result = other;
        }
        if (active) {
          setSvg(result);
          setError("");
        }
      } catch (reason) {
        if (active) {
          setSvg("");
          setError(reason instanceof Error ? reason.message : "The diagram could not be rendered.");
        }
      }
    };
    render();
    return () => { active = false; };
  }, [chart, reactId, theme, phone]);

  useEffect(() => {
    const box = boxRef.current;
    if (!box || !width) return;
    const update = () => {
      const shown = box.querySelector("svg")?.getBoundingClientRect().width ?? width;
      setSmall(shown / width < READABLE_SCALE);
    };
    const observer = new ResizeObserver(update);
    observer.observe(box);
    return () => observer.disconnect();
  }, [width]);

  useEffect(() => {
    const pan = panRef.current;
    if (!expanded || !pan) return;
    dialogRef.current?.showModal();
    pan.scrollLeft = (pan.scrollWidth - pan.clientWidth) / 2;
  }, [expanded]);

  if (error) {
    return <div className="mermaid-error" role="alert"><strong>Diagram error</strong><span>{error}</span></div>;
  }

  return <>
    <div className="mermaid-diagram" ref={boxRef} aria-label="System diagram" dangerouslySetInnerHTML={{ __html: svg }} />
    {phone && small && <button className="mermaid-expand" type="button" aria-haspopup="dialog" onClick={() => setExpanded(true)}>View larger</button>}
    {expanded && <dialog className="mermaid-dialog" ref={dialogRef} aria-label="Larger system diagram" onClose={() => setExpanded(false)}>
      <div className="mermaid-dialog-head"><span>Drag to move around</span><button type="button" onClick={() => dialogRef.current?.close()}>Close</button></div>
      <div className="mermaid-dialog-pan" ref={panRef} tabIndex={0}><div style={{ width }} dangerouslySetInnerHTML={{ __html: svg }} /></div>
    </dialog>}
  </>;
}
