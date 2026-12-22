import React, { useEffect, useRef, useState } from 'react';
import { Mail, Share2 } from 'lucide-react';
import { getText } from '../i18n';
import type { Lang } from '../types';
import { trackEvent } from '../utils/analytics';

interface FooterProps {
  lang: Lang;
  onStartPractice: () => void;
}

export const Footer: React.FC<FooterProps> = ({ lang, onStartPractice }) => {
  const f = getText(lang).footer;
  const [copied, setCopied] = useState(false);
  const resetTimerRef = useRef<number | null>(null);

  const contactMailto = `mailto:ayazashy@gmail.com?subject=${encodeURIComponent(f.contactSubject)}`;

  useEffect(() => {
    return () => {
      if (resetTimerRef.current !== null) {
        window.clearTimeout(resetTimerRef.current);
      }
    };
  }, []);

  const markCopied = () => {
    setCopied(true);
    if (resetTimerRef.current !== null) {
      window.clearTimeout(resetTimerRef.current);
    }
    resetTimerRef.current = window.setTimeout(() => {
      setCopied(false);
      resetTimerRef.current = null;
    }, 2500);
  };

  const handleShare = async () => {
    const url = window.location.origin + window.location.pathname;
    const shareData = {
      title: f.shareTitle,
      text: f.shareText,
      url,
    };

    if (typeof navigator !== 'undefined' && typeof navigator.share === 'function') {
      try {
        await navigator.share(shareData);
        trackEvent('platform_shared', { method: 'web_share', course: 'math151' });
        return;
      } catch (err) {
        if (err instanceof DOMException && err.name === 'AbortError') {
          return;
        }
      }
    }

    if (typeof navigator !== 'undefined' && navigator.clipboard?.writeText) {
      try {
        await navigator.clipboard.writeText(url);
        markCopied();
        trackEvent('platform_shared', { method: 'clipboard', course: 'math151' });
      } catch {
        // Ignore clipboard permission errors silently
      }
    }
  };

  return (
    <footer
      data-site-footer="true"
      className="border-t border-slate-200 dark:border-slate-800 bg-white dark:bg-[#131920] py-4 text-xs text-slate-600 dark:text-slate-300 mt-auto"
    >
      <div className="mx-auto flex max-w-5xl flex-col items-center justify-between gap-3 px-3 sm:flex-row sm:flex-wrap sm:px-5">
        {/* Brand */}
        <div className="flex items-center gap-2 font-bold text-slate-900 dark:text-slate-100">
          <span
            className="h-2 w-2 shrink-0 rounded-full bg-blue-700 dark:bg-blue-400"
            aria-hidden="true"
          />
          <span>
            {f.courseTitle} |{' '}
            <span dir="ltr" className="font-mono">
              {f.courseCode}
            </span>
          </span>
        </div>

        {/* Credit + Domain + Share + Contact */}
        <div className="flex flex-wrap items-center justify-center gap-2">
          <span className="font-semibold text-slate-700 dark:text-slate-200">
            {f.credit}
          </span>

          <a
            href="https://yazan01.sa"
            target="_blank"
            rel="noopener noreferrer"
            dir="ltr"
            className="rounded border border-blue-200 dark:border-blue-900 bg-blue-50 dark:bg-blue-950/40 px-2.5 py-1 font-mono font-bold text-blue-800 dark:text-blue-300 hover:border-blue-700"
          >
            yazan01.sa
          </a>

          <button
            type="button"
            onClick={handleShare}
            className="inline-flex items-center gap-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] px-2.5 py-1 font-semibold text-slate-700 dark:text-slate-200 hover:border-blue-700 cursor-pointer"
          >
            <Share2 className="h-3.5 w-3.5 text-blue-700 dark:text-blue-400" />
            <span>{copied ? f.copied : f.share}</span>
          </button>

          <a
            href={contactMailto}
            title="ayazashy@gmail.com"
            aria-label={f.contactAria}
            onClick={() => trackEvent('footer_contact_clicked', { course: 'math151' })}
            className="inline-flex items-center gap-1.5 rounded border border-slate-200 dark:border-slate-700 bg-[#FAFAF9] dark:bg-[#0B0F14] px-2.5 py-1 font-semibold text-slate-700 dark:text-slate-200 hover:border-blue-700"
          >
            <Mail className="h-3.5 w-3.5 text-blue-700 dark:text-blue-400" />
            <span>{f.contact}</span>
          </a>
        </div>

        {/* Quick link & Copyright */}
        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={onStartPractice}
            className="font-semibold text-blue-700 dark:text-blue-400 hover:underline cursor-pointer"
          >
            {f.quickLink}
          </button>
          <span dir="ltr" className="font-mono text-slate-500 dark:text-slate-400">
            © 2026
          </span>
        </div>
      </div>
    </footer>
  );
};
