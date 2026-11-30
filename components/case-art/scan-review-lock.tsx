"use client";

import { useState, type CSSProperties } from "react";
import { Explainer, Steps } from "./explainer";
import { PixelArt } from "./pixel-art";
import { sprites } from "./sprites";
import styles from "./case-art.module.css";

const W = 72;
const H = 48;
// Boxes are [x, y, width, height] on the 72 × 48 house grid.
const objects = [
  { name: "Siding", confidence: "High", boxes: [[4, 14, 48, 22]] },
  { name: "Windows", confidence: "High", boxes: [[7, 17, 12, 13], [36, 17, 12, 13]] },
  { name: "Door", confidence: "Medium", boxes: [[21, 18, 13, 18]] },
  { name: "Foundation", confidence: "Low", boxes: [[4, 35, 48, 8]] },
  { name: "Railing", confidence: null, boxes: [[52, 26, 19, 11]] },
] as const;

const steps = [
  { label: "1 Photo", text: "The contractor photographs the outside of the house." },
  { label: "2 AI suggests", text: "The AI finds four of the five object types and gives each a confidence level. It misses the railing." },
  { label: "3 Contractor reviews", text: "The contractor adds the missing railing and checks the low-confidence foundation, which is partly hidden by a bush." },
  { label: "4 Send", text: "Sending the quote locks version 1. The customer's copy and the contractor's record now match." },
  { label: "5 Later change", text: "A later change creates version 2. Version 1 stays exactly as it was sent." },
] as const;

export function ScanReviewLock() {
  const [step, setStep] = useState(0);
  const visible = (index: number) => (index === 4 ? step >= 2 : step >= 1);
  const result = (index: number) => {
    if (!visible(index)) return step === 0 ? "Not scanned yet" : "Missed by the AI";
    if (index === 4) return "Added by the contractor";
    return `${objects[index].confidence} confidence${step >= 2 ? ", reviewed" : ""}`;
  };

  return <Explainer title="Scan, review, lock" intro="Follow one quote from the first photo to a later change." note="Illustration only. The house, detections and confidence levels are examples, not real FieldVue output.">
    <Steps label="Quote steps" labels={steps.map((item) => item.label)} active={step} onSelect={setStep} />
    <div className={styles.scan}>
      <div className={styles.house}>
        <PixelArt rows={sprites.house} />
        {objects.flatMap((object, index) => visible(index) ? object.boxes.map(([x, y, w, h]) => <span
          key={`${object.name}-${x}`}
          aria-hidden="true"
          className={`${styles.detection} ${index === 4 ? styles.byHand : styles[`conf${object.confidence}`]}`}
          style={{ left: `${(x / W) * 100}%`, top: `${(y / H) * 100}%`, width: `${(w / W) * 100}%`, height: `${(h / H) * 100}%` } as CSSProperties}
        ><i>{index + 1}</i></span>) : [])}
      </div>
      <div className={styles.scanSide}>
        <div role="list" className={styles.findings}>
          {objects.map((object, index) => <div role="listitem" key={object.name} className={visible(index) ? "" : styles.pending}><i>{index + 1}</i><strong>{object.name}</strong><span>{result(index)}</span></div>)}
        </div>
        <div className={styles.versions}>
          <div className={step >= 3 ? styles.locked : ""}>{step >= 3 && <PixelArt rows={sprites.lock} />}<strong>Version 1</strong><span>{step >= 3 ? "Sent and locked" : "Draft"}</span></div>
          {step === 4 && <div><strong>Version 2</strong><span>New draft</span></div>}
        </div>
      </div>
    </div>
    <p className={styles.status} aria-live="polite">{steps[step].text}</p>
  </Explainer>;
}
