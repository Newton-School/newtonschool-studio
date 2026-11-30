import type { ComponentType, ReactNode } from "react";
import { coverStyle } from "@/lib/case-cover";
import { CampusEvening } from "./campus-evening";
import { covers } from "./covers";
import { FiveRoses } from "./five-roses";
import { HiddenFailure } from "./hidden-failure";
import { marks } from "./marks";
import { PixelArt } from "./pixel-art";
import { ScanReviewLock } from "./scan-review-lock";
import { SortingLine } from "./sorting-line";
import { spots } from "./spots";
import { StateTiles } from "./state-tiles";
import styles from "./case-art.module.css";

const explainers: Record<string, { slug: string; Component: ComponentType }> = {
  "five-roses": { slug: "zuvees", Component: FiveRoses },
  "campus-evening": { slug: "rishiverse", Component: CampusEvening },
  "scan-review-lock": { slug: "maverick-fieldvue", Component: ScanReviewLock },
  "sorting-line": { slug: "iitr-collaboration", Component: SortingLine },
  "state-tiles": { slug: "iitr-collaboration", Component: StateTiles },
  "hidden-failure": { slug: "system-design-simulator", Component: HiddenFailure },
};

const incidentLabels: Record<string, string> = { fixed: "Fixed", improved: "Improved", partial: "Partly addressed", open: "Open risk" };
const timelineLabels: Record<string, string> = { start: "Start", build: "Build", launch: "Launch", plan: "Planned work", before: "Before our work" };
const statusLabels: Record<string, string> = {
  live: "Live",
  built: "Built",
  designed: "Designed",
  proposed: "Proposed",
  partial: "Partial",
  open: "Open risk",
  "handed-over": "Handed over",
  "not-yet": "Not yet",
};

/** Small shared marks: decision markers, incident pairs, timeline markers and status badges. */
export function CaseMark({ kind, name }: { kind: "marker" | "incident" | "timeline" | "status"; name: string }) {
  const group: Record<string, readonly string[]> = { marker: marks.markers, incident: marks.incidents, timeline: marks.timeline, status: marks.status }[kind];
  const rows = group[name];
  if (!rows) throw new Error(`Unknown case study ${kind}: "${name}"`);
  if (kind === "marker") return <span className={`${styles.scope} ${styles.marker}`} aria-hidden="true"><PixelArt rows={rows} /></span>;
  if (kind === "timeline") return <span className={`${styles.scope} ${styles.milestone}`} role="img" aria-label={timelineLabels[name]}><PixelArt rows={rows} /></span>;
  if (kind === "incident") return <span className={`${styles.scope} ${styles.incident}`}><PixelArt rows={rows} /><b>{incidentLabels[name]}</b></span>;
  return <span className={`${styles.scope} ${styles.badge}`}><PixelArt rows={rows} />{statusLabels[name]}</span>;
}

/** The wide scene below the metrics. Studies without one show nothing. */
export function CaseCover({ slug }: { slug: string }) {
  if (!(slug in covers)) return null;
  const cover = covers[slug as keyof typeof covers];
  return <div className={`${styles.scope} ${styles.cover}`} style={coverStyle(slug)} aria-hidden="true">
    <PixelArt rows={cover.wide} className={styles.wide} />
    <PixelArt rows={cover.phone} className={styles.phone} />
  </div>;
}

/** Renders <figure data-pixel="name"> from a case study. Spot art uses the figcaption as its text. */
export function CaseFigure({ name, children }: { name: string; children?: ReactNode }) {
  if (name.startsWith("divider-")) {
    const slug = name.slice("divider-".length);
    if (slug in marks.dividers) return <div className={`${styles.scope} ${styles.divider}`} style={coverStyle(slug)} aria-hidden="true"><PixelArt rows={marks.dividers[slug as keyof typeof marks.dividers]} /></div>;
  }
  if (name in explainers) {
    const { slug, Component } = explainers[name];
    return <div className={`${styles.scope} ${styles.block}`} style={coverStyle(slug)}><Component /></div>;
  }
  if (name in spots) {
    const spot = spots[name as keyof typeof spots];
    return <figure className={`${styles.scope} ${styles.block} ${styles.spot}`} style={coverStyle(spot.slug)}><div className={styles.spotArt}><PixelArt rows={spot.rows} /></div>{children}</figure>;
  }
  throw new Error(`Unknown case study art: "${name}"`);
}
