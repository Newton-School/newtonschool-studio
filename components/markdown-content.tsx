import { Children, isValidElement, type ReactElement, type ReactNode } from "react";
import ReactMarkdown, { type Components } from "react-markdown";
import rehypeHighlight from "rehype-highlight";
import rehypeRaw from "rehype-raw";
import remarkGfm from "remark-gfm";
import { CaseFigure, CaseMark } from "@/components/case-art";
import { CopyButton } from "@/components/copy-button";
import { MermaidDiagram } from "@/components/mermaid-diagram";
import { PixelIcon, type PixelIconName } from "@/components/pixel-icon";
import { rehypeCaseFormat } from "@/lib/rehype-case-format";

function textFromNode(node: ReactNode): string {
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textFromNode).join("");
  if (isValidElement<{ children?: ReactNode }>(node)) return textFromNode(node.props.children);
  return "";
}

const factIcons: Record<string, PixelIconName> = {
  client: "building",
  partners: "building",
  partner: "building",
  "what we built": "blocks",
  "what we did": "blocks",
  shape: "blocks",
  scale: "blocks",
  team: "people",
  duration: "hourglass",
  delivery: "hourglass",
  engagement: "hourglass",
  outcome: "flag",
  principle: "spark",
};

function calloutFacts(paragraph: ReactNode) {
  if (!isValidElement<{ children?: ReactNode }>(paragraph) || paragraph.type !== "p") return null;
  const facts: { label: string; value: ReactNode[] }[] = [];
  for (const part of Children.toArray(paragraph.props.children)) {
    if (isValidElement<{ children?: ReactNode }>(part) && part.type === "b") {
      const label = textFromNode(part.props.children).trim();
      if (!label.endsWith(":")) return null;
      facts.push({ label: label.slice(0, -1), value: [] });
    } else if (facts.length) {
      facts[facts.length - 1].value.push(typeof part === "string" ? part.trim() : part);
    } else if (typeof part !== "string" || part.trim()) {
      return null;
    }
  }
  if (facts.length < 2) return null;
  return <dl className="callout-facts" key="callout-facts">{facts.map((fact) => <div key={fact.label}><dt>{factIcons[fact.label.toLowerCase()] && <PixelIcon name={factIcons[fact.label.toLowerCase()]} />}{fact.label}</dt><dd>{fact.value}</dd></div>)}</dl>;
}

const evidenceLabels: Record<string, string> = { measured: "Measured", tested: "Tested", reported: "From records", proposed: "Proposed" };

function Heading({ level: Level, id, children }: { level: "h2" | "h3"; id?: string; children?: ReactNode }) {
  const label = textFromNode(children).trim();
  return <Level id={id}>{children}{id && <CopyButton className="heading-link" sectionId={id} label={`Copy link to ${label}`}>#</CopyButton>}</Level>;
}

const components: Components = {
  aside({ className, children, ...props }) {
    if (!className?.includes("callout")) return <aside className={className} {...props}>{children}</aside>;
    const items = Children.map(children, (child) => calloutFacts(child) ?? child);
    return <aside className={className} {...props}>{items}</aside>;
  },
  figure({ node, children, ...props }) {
    const art = node?.properties?.dataPixel;
    if (typeof art === "string") return <CaseFigure name={art}>{children}</CaseFigure>;
    return <figure {...props}>{children}</figure>;
  },
  span({ node, children, ...props }) {
    const tags = node?.properties ?? {};
    if (typeof tags.dataEvidence === "string") {
      const label = evidenceLabels[tags.dataEvidence];
      if (!label) throw new Error(`Unknown evidence label: "${tags.dataEvidence}"`);
      return <span className={`evidence evidence-${tags.dataEvidence}`}>{label}</span>;
    }
    for (const kind of ["marker", "incident", "timeline", "status"] as const) {
      const name = tags[`data${kind[0].toUpperCase()}${kind.slice(1)}`];
      if (typeof name === "string") return <CaseMark kind={kind} name={name} />;
    }
    return <span {...props}>{children}</span>;
  },
  pre({ children }) {
    const child = Children.only(children);
    if (isValidElement(child)) {
      const props = (child as ReactElement<{ className?: string; children?: unknown }>).props;
      if (props.className?.includes("language-mermaid")) {
        return <MermaidDiagram chart={String(props.children ?? "").replace(/\n$/, "")} />;
      }
    }
    return <div className="code-block"><pre>{children}</pre><CopyButton className="code-copy" text={textFromNode(children).replace(/\n$/, "")} label="Copy code">Copy</CopyButton></div>;
  },
  a({ href = "", title, children, ...props }) {
    const external = href.startsWith("http://") || href.startsWith("https://");
    // Links titled "Explained on: …" define a term, so they look quieter than source links.
    const term = title?.startsWith("Explained on: ");
    return <a href={href} title={title} {...props} {...(term ? { className: "term-link" } : {})} {...(external ? { target: "_blank", rel: "noreferrer" } : {})}>{children}</a>;
  },
  img({ alt = "", ...props }) {
    return <img alt={alt} loading="lazy" {...props} />;
  },
  table({ children, ...props }) {
    return <div className="table-scroll" role="region" aria-label="Scrollable table" tabIndex={0}><table {...props}>{children}</table></div>;
  },
  h2({ id, children }) {
    return <Heading level="h2" id={id}>{children}</Heading>;
  },
  h3({ id, children }) {
    return <Heading level="h3" id={id}>{children}</Heading>;
  },
};

export function MarkdownContent({ content }: { content: string }) {
  return <div className="markdown-body"><ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeRaw, rehypeCaseFormat, rehypeHighlight]} components={components}>{content}</ReactMarkdown></div>;
}
