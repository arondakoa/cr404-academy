import { useState } from "react";
import { linkMap } from "./chapters.js";

const SPONSORED_PREFIXES = [
  "https://referral.masterschool.com/",
  "https://joinmsit.de",
  "https://www.youtube.com/@msit.official",
];

function linkRel(href) {
  const value = href.toLowerCase();
  if (SPONSORED_PREFIXES.some((prefix) => value.startsWith(prefix))) {
    return "sponsored noopener";
  }
  return "noreferrer";
}

function resolveHref(href) {
  if (!href) return null;
  const trimmed = href.trim();
  if (trimmed.startsWith("#")) return trimmed;
  const file = trimmed.split("/").pop();
  if (linkMap[file]) return `#/${linkMap[file]}`;
  if (/^https:\/\/[^\s]+$/.test(trimmed)) return trimmed;
  return null;
}

function Inline({ text, marker }) {
  const pattern = /(`[^`]+`)|(\*\*[^*]+?\*\*)|(\[[^\]]+\]\([^)\s]+\))/g;
  const nodes = [];
  let last = 0;
  let index = 0;
  for (const match of text.matchAll(pattern)) {
    if (match.index > last) nodes.push(text.slice(last, match.index));
    const token = match[0];
    const key = `${marker}-${index}`;
    if (token.startsWith("`")) {
      nodes.push(<code key={key}>{token.slice(1, -1)}</code>);
    } else if (token.startsWith("**")) {
      nodes.push(
        <strong key={key}>
          <Inline text={token.slice(2, -2)} marker={key} />
        </strong>,
      );
    } else {
      const label = token.slice(1, token.indexOf("]"));
      const href = resolveHref(token.slice(token.indexOf("(") + 1, -1));
      if (!href) {
        nodes.push(label);
      } else if (href.startsWith("#")) {
        nodes.push(
          <a key={key} href={href}>
            {label}
          </a>,
        );
      } else {
        nodes.push(
          <a key={key} href={href} target="_blank" rel={linkRel(href)}>
            {label}
          </a>,
        );
      }
    }
    index += 1;
    last = match.index + token.length;
  }
  if (last < text.length) nodes.push(text.slice(last));
  return nodes;
}

function CodeBlock({ code, lang }) {
  const [copied, setCopied] = useState(false);
  async function copy() {
    try {
      await navigator.clipboard.writeText(code);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1600);
    } catch {
      setCopied(false);
    }
  }
  if (lang === "mermaid") {
    return (
      <details className="mermaid">
        <summary>Diagramm als Mermaid-Text</summary>
        <pre>
          <code>{code}</code>
        </pre>
      </details>
    );
  }
  return (
    <div className="codeblock">
      <div className="codeblock-bar">
        <span>{lang || "Text"}</span>
        <button type="button" onClick={copy}>
          {copied ? "Kopiert" : "Kopieren"}
        </button>
      </div>
      <pre>
        <code>{code}</code>
      </pre>
    </div>
  );
}

function parseMarkdown(source) {
  const lines = source.replace(/\r\n/g, "\n").split("\n");
  const blocks = [];
  let index = 0;

  while (index < lines.length) {
    const line = lines[index];
    if (!line.trim()) {
      index += 1;
      continue;
    }
    if (line.startsWith("```")) {
      const lang = line.slice(3).trim();
      const body = [];
      index += 1;
      while (index < lines.length && !lines[index].startsWith("```")) {
        body.push(lines[index]);
        index += 1;
      }
      index += 1;
      blocks.push({ type: "code", lang, text: body.join("\n") });
      continue;
    }
    if (line.startsWith("|")) {
      const rows = [];
      while (index < lines.length && lines[index].startsWith("|")) {
        rows.push(lines[index]);
        index += 1;
      }
      const parsed = rows
        .map((row) =>
          row
            .replace(/^\|/, "")
            .replace(/\|$/, "")
            .split("|")
            .map((cell) => cell.trim()),
        )
        .filter((cells) => !cells.every((cell) => /^:?-+:?$/.test(cell)));
      blocks.push({ type: "table", rows: parsed, text: parsed.flat().join(" ") });
      continue;
    }
    if (line.startsWith(">")) {
      const quote = [];
      while (index < lines.length && lines[index].startsWith(">")) {
        quote.push(lines[index].replace(/^>\s?/, ""));
        index += 1;
      }
      const text = quote.join(" ");
      blocks.push({ type: "quote", text });
      continue;
    }
    const heading = /^(#{1,3})\s+(.*)$/.exec(line);
    if (heading) {
      blocks.push({
        type: "heading",
        level: heading[1].length,
        text: heading[2],
      });
      index += 1;
      continue;
    }
    if (/^---+$/.test(line.trim())) {
      blocks.push({ type: "hr", text: "" });
      index += 1;
      continue;
    }
    if (/^[-*]\s+/.test(line)) {
      const items = [];
      while (index < lines.length && /^[-*]\s+/.test(lines[index])) {
        items.push(lines[index].replace(/^[-*]\s+/, ""));
        index += 1;
      }
      blocks.push({ type: "ul", items, text: items.join(" ") });
      continue;
    }
    if (/^\d+\.\s+/.test(line)) {
      const items = [];
      while (index < lines.length && /^\d+\.\s+/.test(lines[index])) {
        items.push(lines[index].replace(/^\d+\.\s+/, ""));
        index += 1;
      }
      blocks.push({ type: "ol", items, text: items.join(" ") });
      continue;
    }
    const paragraph = [];
    while (
      index < lines.length &&
      lines[index].trim() &&
      !lines[index].startsWith("```") &&
      !lines[index].startsWith("|") &&
      !lines[index].startsWith(">") &&
      !/^(#{1,3})\s+/.test(lines[index]) &&
      !/^[-*]\s+/.test(lines[index]) &&
      !/^\d+\.\s+/.test(lines[index])
    ) {
      paragraph.push(lines[index].trim());
      index += 1;
    }
    const text = paragraph.join(" ");
    blocks.push({ type: "p", text });
  }
  return blocks;
}

function groupSections(blocks) {
  const prelude = [];
  const sections = [];
  let current = null;
  for (const block of blocks) {
    if (block.type === "heading" && block.level === 2) {
      current = { id: slug(block.text), heading: block, blocks: [] };
      sections.push(current);
    } else if (current) {
      current.blocks.push(block);
    } else {
      prelude.push(block);
    }
  }
  return { prelude, sections };
}

function slug(text) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9äöüß]+/gi, "-")
    .replace(/^-|-$/g, "");
}

function Blocks({ blocks, marker }) {
  return blocks.map((block, index) => {
    const key = `${marker}-${index}`;
    if (block.type === "heading") {
      const Tag = `h${block.level}`;
      return (
        <Tag key={key} id={block.level === 2 ? slug(block.text) : undefined}>
          <Inline text={block.text} marker={key} />
        </Tag>
      );
    }
    if (block.type === "p") {
      return (
        <p key={key}>
          <Inline text={block.text} marker={key} />
        </p>
      );
    }
    if (block.type === "quote") {
      return (
        <blockquote key={key}>
          <Inline text={block.text} marker={key} />
        </blockquote>
      );
    }
    if (block.type === "ul" || block.type === "ol") {
      const Tag = block.type;
      return (
        <Tag key={key}>
          {block.items.map((item, itemIndex) => (
            <li key={`${key}-${itemIndex}`}>
              <Inline text={item} marker={`${key}-${itemIndex}`} />
            </li>
          ))}
        </Tag>
      );
    }
    if (block.type === "code") {
      return <CodeBlock key={key} code={block.text} lang={block.lang} />;
    }
    if (block.type === "table") {
      const [head, ...body] = block.rows;
      return (
        <div key={key} className="table-wrap">
          <table>
            {head ? (
              <thead>
                <tr>
                  {head.map((cell, cellIndex) => (
                    <th key={cellIndex}>
                      <Inline text={cell} marker={`${key}-h${cellIndex}`} />
                    </th>
                  ))}
                </tr>
              </thead>
            ) : null}
            <tbody>
              {body.map((row, rowIndex) => (
                <tr key={rowIndex}>
                  {row.map((cell, cellIndex) => (
                    <td key={cellIndex}>
                      <Inline text={cell} marker={`${key}-r${rowIndex}c${cellIndex}`} />
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
    }
    if (block.type === "hr") return <hr key={key} />;
    return null;
  });
}

export function MarkdownView({ source, filter = "" }) {
  const { prelude, sections } = groupSections(parseMarkdown(source));
  const query = filter.trim().toLowerCase();
  const visible = sections.filter((section) => {
    if (!query) return true;
    return section.heading.text.toLowerCase().includes(query);
  });
  return (
    <article>
      <Blocks blocks={prelude} marker="pre" />
      {query && visible.length === 0 ? (
        <p>Kein Eintrag passt zu „{filter.trim()}“.</p>
      ) : null}
      {visible.map((section) => (
        <section key={section.id}>
          <Blocks blocks={[section.heading, ...section.blocks]} marker={section.id} />
        </section>
      ))}
    </article>
  );
}
