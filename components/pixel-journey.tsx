import { PixelIcon } from "@/components/pixel-icon";

// Label positions match the gate centres in the 168-column "art-journey" grid.
const gates = [
  { name: "Problem contract", left: "25.3%" },
  { name: "System contract", left: "38.4%" },
  { name: "Executable acceptance", left: "51.5%" },
  { name: "Production evidence", left: "64.6%" },
  { name: "Ownership transfer", left: "77.7%" },
] as const;

export function PixelJourney() {
  return <figure className="px-journey">
    <div className="px-journey-stage">
      <PixelIcon name="art-journey" fluid className="px-journey-art" />
      <div className="px-journey-ends" aria-hidden="true"><span style={{ left: "9%" }}>Hard problem</span><span style={{ left: "92.5%" }}>In production</span></div>
      <ol className="px-journey-gates">{gates.map((gate) => <li key={gate.name} style={{ left: gate.left }}>{gate.name}</li>)}</ol>
    </div>
    <figcaption>The path we design for: five evidence gates between the hard problem and production.</figcaption>
  </figure>;
}
