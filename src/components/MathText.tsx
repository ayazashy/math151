import React from 'react';
import katex from 'katex';

interface MathTextProps {
  text: string;
  className?: string;
  dir?: 'ltr' | 'rtl';
}

function renderKatexSafe(expr: string, displayMode: boolean): string {
  try {
    return katex.renderToString(expr, {
      displayMode,
      throwOnError: false,
      strict: 'ignore',
    });
  } catch {
    return expr;
  }
}

export const LatexBlock: React.FC<{ tex: string; displayMode?: boolean; className?: string }> = ({
  tex,
  displayMode = true,
  className = '',
}) => {
  const html = renderKatexSafe(tex, displayMode);
  return (
    <div
      dir="ltr"
      className={`max-w-full overflow-x-auto overflow-y-hidden py-0.5 ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
};

function renderPlainLines(text: string, keyPrefix: string): React.ReactNode {
  const lines = text.split('\n');
  if (lines.length === 1) return text;
  return (
    <React.Fragment key={keyPrefix}>
      {lines.map((line, lIdx) => (
        <React.Fragment key={lIdx}>
          {lIdx > 0 && <br />}
          {line}
        </React.Fragment>
      ))}
    </React.Fragment>
  );
}

/**
 * Finds the matching closing `**` outside of inline `$...$` math and `` `...` `` code spans.
 */
function findClosingBold(input: string, from: number): number {
  let i = from;
  while (i < input.length) {
    if (input[i] === '\n' && input[i + 1] === '\n') return -1;
    if (input[i] === '`') {
      const endCode = input.indexOf('`', i + 1);
      const nextNl = input.indexOf('\n', i + 1);
      if (endCode !== -1 && (nextNl === -1 || endCode < nextNl)) {
        i = endCode + 1;
        continue;
      }
    }
    if (input[i] === '$' && input[i + 1] !== '$') {
      const endMath = input.indexOf('$', i + 1);
      const nextNl = input.indexOf('\n', i + 1);
      if (endMath !== -1 && (nextNl === -1 || endMath < nextNl)) {
        i = endMath + 1;
        continue;
      }
    }
    if (input[i] === '*' && input[i + 1] === '*') {
      return i;
    }
    i++;
  }
  return -1;
}

/**
 * Left-to-right inline tokenizer supporting:
 * - **bold** (may contain inline $...$ KaTeX and `code`)
 * - `code` (literal inline monospace)
 * - $...$ (inline KaTeX)
 */
function renderInlineTokens(input: string, keyPrefix: string): React.ReactNode[] {
  const nodes: React.ReactNode[] = [];
  let buf = '';
  let i = 0;
  let seq = 0;

  const flush = () => {
    if (!buf) return;
    nodes.push(renderPlainLines(buf, `${keyPrefix}-t-${seq++}`));
    buf = '';
  };

  while (i < input.length) {
    // Bold: **...**
    if (input[i] === '*' && input[i + 1] === '*') {
      const close = findClosingBold(input, i + 2);
      if (close > i + 2) {
        flush();
        const inner = input.slice(i + 2, close);
        nodes.push(
          <strong key={`${keyPrefix}-b-${seq++}`} className="font-bold text-slate-900 dark:text-slate-100">
            {renderInlineTokens(inner, `${keyPrefix}-bi-${seq}`)}
          </strong>
        );
        i = close + 2;
        continue;
      }
    }

    // Inline code: `...`
    if (input[i] === '`') {
      const close = input.indexOf('`', i + 1);
      const nextNl = input.indexOf('\n', i + 1);
      if (close > i + 1 && (nextNl === -1 || close < nextNl)) {
        flush();
        const code = input.slice(i + 1, close);
        nodes.push(
          <code
            key={`${keyPrefix}-c-${seq++}`}
            dir="ltr"
            className="px-1 py-0.5 rounded bg-slate-100 dark:bg-slate-800 font-mono text-[0.9em] text-blue-800 dark:text-blue-300"
          >
            {code}
          </code>
        );
        i = close + 1;
        continue;
      }
    }

    // Inline KaTeX: $...$
    if (input[i] === '$' && input[i + 1] !== '$') {
      const close = input.indexOf('$', i + 1);
      const nextNl = input.indexOf('\n', i + 1);
      if (close > i + 1 && (nextNl === -1 || close < nextNl)) {
        flush();
        const expr = input.slice(i + 1, close).trim();
        nodes.push(
          <span
            key={`${keyPrefix}-m-${seq++}`}
            dir="ltr"
            className="math-inline"
            dangerouslySetInnerHTML={{ __html: renderKatexSafe(expr, false) }}
          />
        );
        i = close + 1;
        continue;
      }
    }

    buf += input[i];
    i++;
  }

  flush();
  return nodes;
}

export const MathText: React.FC<MathTextProps> = ({ text, className = '', dir = 'ltr' }) => {
  if (!text) return null;

  // Split by fenced code blocks ```...``` and display math $$...$$ first
  const tokens = text.split(/(```[\s\S]*?```|\$\$[\s\S]*?\$\$)/g);

  return (
    <span dir={dir} className={`inline leading-relaxed break-words ${className}`}>
      {tokens.map((tok, idx) => {
        if (!tok) return null;
        if (tok.startsWith('```') && tok.endsWith('```') && tok.length >= 6) {
          const codeBody = tok.slice(3, -3).replace(/^[a-zA-Z0-9_-]*\r?\n/, '').replace(/\r?\n$/, '');
          return (
            <span
              key={idx}
              dir="ltr"
              className="block my-2 max-w-full overflow-x-auto rounded border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-[#0B0F14] px-3 py-2 font-mono text-[11px] leading-snug text-slate-800 dark:text-slate-200 whitespace-pre"
            >
              {codeBody}
            </span>
          );
        }
        if (tok.startsWith('$$') && tok.endsWith('$$') && tok.length > 4) {
          const expr = tok.slice(2, -2).trim();
          return (
            <span
              key={idx}
              dir="ltr"
              className="block my-1.5 max-w-full overflow-x-auto overflow-y-hidden"
              dangerouslySetInnerHTML={{ __html: renderKatexSafe(expr, true) }}
            />
          );
        }
        return <React.Fragment key={idx}>{renderInlineTokens(tok, `s${idx}`)}</React.Fragment>;
      })}
    </span>
  );
};
