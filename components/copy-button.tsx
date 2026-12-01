"use client";

import { useEffect, useRef, useState } from "react";

type Props = {
  /** The text to copy. */
  text?: string;
  /** Copies a link to this section instead. */
  sectionId?: string;
  label: string;
  className: string;
  children: string;
};

export function CopyButton({ text, sectionId, label, className, children }: Props) {
  const [state, setState] = useState<"idle" | "copied" | "failed">("idle");
  const timer = useRef<number | undefined>(undefined);
  useEffect(() => () => window.clearTimeout(timer.current), []);

  const copy = async () => {
    const value = sectionId ? `${window.location.origin}${window.location.pathname}#${sectionId}` : text ?? "";
    try {
      await navigator.clipboard.writeText(value);
      setState("copied");
    } catch {
      setState("failed");
    }
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => setState("idle"), 2000);
  };

  return <>
    <button className={className} type="button" aria-label={label} title={label} onClick={copy}>{state === "copied" ? "Copied" : state === "failed" ? "Couldn't copy" : children}</button>
    <span className="sr-only" role="status">{state === "copied" ? "Copied" : state === "failed" ? "Couldn't copy" : ""}</span>
  </>;
}
