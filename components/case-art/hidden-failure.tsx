"use client";

import { useState, type CSSProperties } from "react";
import { Explainer, Steps } from "./explainer";
import { PixelArt } from "./pixel-art";
import { sprites } from "./sprites";
import styles from "./case-art.module.css";

type Component = { name: string; load: number; p99: string; rejected: string; failing?: boolean };

const userPath: Component[] = [
  { name: "Authentication", load: 3.7, p99: "31.9 ms", rejected: "0" },
  { name: "Order service (A)", load: 6.6, p99: "30.1 ms", rejected: "0" },
  { name: "Payment (stable)", load: 20.8, p99: "77.3 ms", rejected: "0" },
];
const background: Component[] = [
  { name: "Warehouse fulfilment", load: 30.5, p99: "65.3 ms", rejected: "0" },
  { name: "Email notification", load: 71.5, p99: "4.82 s", rejected: "4,437", failing: true },
];
const CELLS = 20;

function Node({ item }: { item: Component }) {
  return <div role="listitem" className={item.failing ? `${styles.node} ${styles.failing}` : styles.node}>
    <div className={styles.flow} aria-hidden="true">
      <div className={styles.lane}>{[0, 1, 2].map((index) => <i key={index} style={{ "--i": index } as CSSProperties} />)}</div>
      <PixelArt rows={sprites.server} />
      {item.failing && <><div className={styles.queue}>{Array.from({ length: 6 }, (_, index) => <i key={index} />)}</div><div className={styles.rejects}>{[0, 1, 2].map((index) => <i key={index} style={{ "--i": index } as CSSProperties} />)}</div></>}
    </div>
    <strong>{item.name}</strong>
    <div className={styles.load} aria-hidden="true">{Array.from({ length: CELLS }, (_, index) => <i key={index} className={index < Math.max(1, Math.round((item.load / 100) * CELLS)) ? styles.on : ""} />)}</div>
    <dl><div><dt>Utilisation</dt><dd>{item.load}%</dd></div><div><dt>p99 latency</dt><dd>{item.p99}</dd></div><div><dt>Rejected</dt><dd>{item.rejected}</dd></div></dl>
  </div>;
}

export function HiddenFailure() {
  const [view, setView] = useState(0);
  return <Explainer title="Everything looks healthy" intro="Start with what users see, then check the work happening behind it." note="Figures are from two 120-second runs with the same seed, and show 5 of the 14 components. User figures leave out background services. Background figures come from the full design. Moving blocks stand for requests or events, stacked blocks for a queue and falling blocks for rejections. The number and speed of blocks are not to scale.">
    <Steps label="Part of the system" labels={["What users see", "Background work"]} active={view} onSelect={setView} />
    {/* The key restarts the short animation whenever the view changes. */}
    <div className={styles.nodes} role="list" key={view}>{(view === 0 ? userPath : background).map((item) => <Node item={item} key={item.name} />)}</div>
    <p className={styles.status} aria-live="polite">{view === 0
      ? <><strong>All 23,968 user requests that finished were successful.</strong> No performance targets were missed. From here, the system looks healthy.</>
      : <><strong>Email notification is saturating.</strong> Its p99 latency is 4.82 seconds and it has rejected 4,437 events. Email had no performance target, so nothing was reported as missed.</>}</p>
  </Explainer>;
}
