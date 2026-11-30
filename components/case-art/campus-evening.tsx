"use client";

import { useState, type CSSProperties } from "react";
import { Explainer, Steps } from "./explainer";
import { PixelArt } from "./pixel-art";
import { sprites } from "./sprites";
import styles from "./case-art.module.css";

const jobs = [
  { time: "6:00 PM", name: "Attendance", art: sprites["block-classroom"], text: "Students whose attendance was not recorded are marked absent, and students and parents are notified. A grace period and manual override guard against wrong marks." },
  { time: "9:30 PM", name: "Late check-ins", art: sprites["block-hostel"], text: "Gate pass data shows who returned late. Their records are updated, and wardens and parents are notified." },
  { time: "12:30 AM", name: "Late fees", art: sprites["block-fees"], text: "Overdue payments are checked against the fee rules. Penalties are applied, a report is created and reminders go out. Scholarship students follow their own rules." },
] as const;
const skies = [styles.dusk, styles.evening, styles.midnight];

export function CampusEvening() {
  const [active, setActive] = useState(0);
  const job = jobs[active];
  return <Explainer title="A campus evening" intro="Pick a time to see which job runs." note="Illustration of the three scheduled jobs. Together, they are the main source of the 80% cut in manual admin work.">
    <Steps label="Time of day" labels={jobs.map((item) => `${item.time} · ${item.name}`)} active={active} onSelect={setActive} />
    <div className={styles.stage}>
      <div className={`${styles.window} ${styles.sky} ${skies[active]}`}>
        <PixelArt rows={active === 0 ? sprites.sun : sprites.moon} className={styles.orb} />
        <div className={styles.track} style={{ "--shift": [0, 36, 72][active] } as CSSProperties}>
          {jobs.map((item, index) => <PixelArt key={item.time} rows={item.art} className={index === active ? styles.lit : styles.unlit} />)}
        </div>
      </div>
    </div>
    <p className={styles.status} aria-live="polite"><strong>{job.time}, {job.name.toLowerCase()}.</strong> {job.text}</p>
  </Explainer>;
}
