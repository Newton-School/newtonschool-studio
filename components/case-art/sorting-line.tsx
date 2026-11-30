"use client";

import { useState, type CSSProperties } from "react";
import { Explainer, Steps } from "./explainer";
import { PixelArt } from "./pixel-art";
import { sprites } from "./sprites";
import styles from "./case-art.module.css";

const stages = [
  { name: "Extract", text: "A scheme, scholarship or job is taken from its source page." },
  { name: "Clean", text: "Text, dates, names and categories are put into one standard format." },
  { name: "Deduplicate", text: "Copies of the same scheme from different sites are found and merged." },
  { name: "Classify", text: "With AI assistance, written eligibility conditions become structured criteria." },
  { name: "Map documents", text: "The scheme is linked to the documents it requires." },
  { name: "Track source", text: "The official link is kept, along with when the page was last seen." },
] as const;
const RESULT = stages.length;

export function SortingLine() {
  const [unsure, setUnsure] = useState(false);
  const [stage, setStage] = useState(0);
  const done = stage === RESULT;
  const [x, y] = !done ? [stage * 16 + 5, 15] : unsure ? [100, 28] : [105, 8];
  const centre = done ? 108 : stage * 16 + 8;
  const shift = Math.min(72, Math.max(0, centre - 24));
  const text = !done ? stages[stage].text : unsure
    ? "The system is unsure about this record, so a person reviews it in the admin panel before it reaches citizens."
    : "The structured record reaches the portal, where it can be matched to a citizen's profile.";

  return <Explainer title="From messy page to usable scheme" intro="Choose a record, then move it through the six stages." note="Illustration of the pipeline. Records the system is unsure about go to manual review instead of straight to citizens.">
    <Steps label="Record type" labels={["Clear eligibility", "Unclear eligibility"]} active={unsure ? 1 : 0} onSelect={(index) => { setUnsure(index === 1); setStage(0); }} />
    <div className={styles.stage}>
      <div className={styles.window}>
        <div className={styles.track} style={{ "--shift": shift } as CSSProperties}>
          <PixelArt rows={sprites.line} />
          <div className={styles.item} style={{ "--x": x, "--y": y } as CSSProperties}>
            <PixelArt rows={stage === 0 ? sprites["item-raw"] : sprites["item-clean"]} />
            {unsure && stage >= 3 && <b aria-hidden="true">?</b>}
          </div>
        </div>
      </div>
    </div>
    <div className={styles.pager}>
      <button type="button" onClick={() => setStage((value) => Math.max(0, value - 1))} disabled={stage === 0}>Back</button>
      <p aria-live="polite"><strong>{done ? (unsure ? "Result: a person reviews it" : "Result: on the portal") : `Stage ${stage + 1} of 6: ${stages[stage].name}`}</strong>{text}</p>
      <button type="button" onClick={() => setStage((value) => Math.min(RESULT, value + 1))} disabled={done}>Next</button>
    </div>
  </Explainer>;
}
