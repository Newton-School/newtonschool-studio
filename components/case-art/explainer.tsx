import type { ReactNode } from "react";
import styles from "./case-art.module.css";

export function Explainer({ title, intro, note, children }: { title: string; intro: string; note: string; children: ReactNode }) {
  return <div className={styles.explainer} role="group" aria-label={title}>
    <div className={styles.head}><span className={styles.tag}>Try it</span><strong>{title}</strong><p>{intro}</p></div>
    {children}
    <p className={styles.note}>{note}</p>
  </div>;
}

export function Steps({ labels, active, onSelect, label }: { labels: readonly string[]; active: number; onSelect: (index: number) => void; label: string }) {
  return <div className={styles.steps} role="group" aria-label={label}>
    {labels.map((text, index) => <button type="button" key={text} aria-pressed={index === active} onClick={() => onSelect(index)}>{text}</button>)}
  </div>;
}
