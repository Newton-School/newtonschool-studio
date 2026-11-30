import type { CSSProperties } from "react";
import styles from "./case-art.module.css";

// Colours for the generated grids. Scenes can override any --art-* variable.
const palette: Record<string, string> = {
  "#": "currentColor",
  a: "var(--px-blue)",
  b: "var(--px-amber)",
  g: "var(--px-green)",
  v: "var(--px-violet)",
  w: "var(--art-w)",
  k: "var(--art-k)",
  p: "var(--art-p)",
  s: "#e0a878",
  t: "#a86f4c",
  h: "var(--art-h)",
  y: "var(--cover-a)",
  z: "var(--cover-b)",
  f: "var(--art-f)",
  d: "var(--art-d)",
  m: "var(--art-m)",
  l: "var(--art-l)",
};

function pathFor(rows: readonly string[], mark: string) {
  let d = "";
  rows.forEach((row, y) => {
    for (let x = 0; x < row.length; x += 1) {
      if (row[x] !== mark) continue;
      const start = x;
      while (row[x + 1] === mark) x += 1;
      d += `M${start} ${y}h${x - start + 1}v1H${start}z`;
    }
  });
  return d;
}

// The size of one art pixel comes from --u, which the styles only set to whole pixels.
export function PixelArt({ rows, className = "", style }: { rows: readonly string[]; className?: string; style?: CSSProperties }) {
  const width = rows[0].length;
  const marks = [...new Set(rows.join(""))].filter((mark) => palette[mark]);
  return <svg className={`${styles.art} ${className}`} viewBox={`0 0 ${width} ${rows.length}`} style={{ ...style, "--cols": width, "--rows": rows.length } as CSSProperties} shapeRendering="crispEdges" aria-hidden="true">
    {marks.map((mark) => <path key={mark} d={pathFor(rows, mark)} fill={palette[mark]} />)}
  </svg>;
}
