"use client";

import { useState } from "react";
import { Explainer } from "./explainer";
import { PixelArt } from "./pixel-art";
import { sprites } from "./sprites";
import styles from "./case-art.module.css";

const MAX = 12;
const sizes = [
  { name: "Standard", needs: 2, art: sprites["bouquet-1"] },
  { name: "Medium", needs: 5, art: sprites["bouquet-2"] },
  { name: "Large", needs: 10, art: sprites["bouquet-3"] },
] as const;

const plural = (count: number, word: string) => `${count} ${word}${count === 1 ? "" : "s"}`;

const either = new Intl.ListFormat("en-GB", { type: "disjunction" });

export function FiveRoses() {
  const [roses, setRoses] = useState(5);
  const available = sizes.filter((size) => roses >= size.needs);
  const hidden = sizes.filter((size) => roses < size.needs);
  const summary = `With ${plural(roses, "rose")}, ${available.length ? `the store can sell ${either.format(available.map((size) => size.name))}` : "the store cannot sell any size"}.${hidden.length ? ` Hidden: ${hidden.map((size) => size.name).join(", ")}.` : " Nothing is hidden."}`;

  return <Explainer title="What can five roses make?" intro="Change the stock and see which sizes stay on sale. The store starts with five pink roses." note="Each count uses the same roses, so it shows what could be made if only that size were ordered. It assumes there is enough wrapping, ribbon and boxes.">
    <div className={styles.roseBar}>
      <div className={styles.roses} aria-hidden="true">{Array.from({ length: MAX }, (_, index) => <PixelArt key={index} rows={sprites.rose} className={index < roses ? "" : styles.ghost} />)}</div>
      <div className={styles.stepper}>
        <button type="button" aria-label="Remove one rose" onClick={() => setRoses((count) => Math.max(0, count - 1))} disabled={roses === 0}>−</button>
        <output aria-label="Roses in stock">{roses}</output>
        <button type="button" aria-label="Add one rose" onClick={() => setRoses((count) => Math.min(MAX, count + 1))} disabled={roses === MAX}>+</button>
      </div>
    </div>
    <div className={styles.bouquets} role="list">
      {sizes.map((size) => {
        const units = Math.floor(roses / size.needs);
        return <div role="listitem" key={size.name} className={units ? styles.bouquet : `${styles.bouquet} ${styles.soldOut}`}>
          <div className={styles.bouquetArt}><PixelArt rows={size.art} /></div>
          <strong>{size.name}</strong>
          <span>Needs {size.needs} roses</span>
          <b>{units ? `Can make ${units}` : "Hidden from store"}</b>
        </div>;
      })}
    </div>
    <p className={styles.status} aria-live="polite">{summary}</p>
  </Explainer>;
}
