'use client';

import { useRef, useLayoutEffect } from 'react';
import { gsap } from '@/lib/gsap';
import { footerData } from '@/data/content';

const SUITE = [
  { name: '구조 도판 3장', href: 'https://changgi.archives.ai.kr/architecture.html' },
  { name: '제품군 허브 · 218점', href: 'https://changgi.archives.ai.kr/hub/' },
  { name: 'archive-tools', href: 'https://archive-tools-web.archives.ai.kr/' },
  { name: 'korea-archive-mcp', href: 'https://korea-archive-mcp.vercel.app/channels' },
  { name: 'archive-bm-tools', href: 'https://archive-bm-tools-web.archives.ai.kr/' },
  { name: '플러그인 마켓', href: 'https://korea-archive-marketplace.archives.ai.kr/' },
];

export default function Footer() {
  const brandRef = useRef<HTMLDivElement>(null);

  useLayoutEffect(() => {
    if (!brandRef.current) return;
    const ctx = gsap.context(() => {
      gsap.from(brandRef.current!.children, {
        opacity: 0,
        y: 24,
        duration: 0.35,
        stagger: 0.08,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: brandRef.current,
          start: 'top 92%',
          toggleActions: 'play none none none',
        },
      });
    }, brandRef);
    return () => ctx.revert();
  }, []);

  return (
    <footer className="bg-surface-dark text-white">
      <div className="px-6 lg:px-12 pt-14 lg:pt-16">
        <div className="max-w-[1200px] mx-auto">
          {/* Colophon row — records management suite */}
          <div className="flex flex-wrap items-center gap-x-5 gap-y-2 pb-6 border-b border-white/10">
            <span className="font-mono text-[10px] tracking-[0.18em] uppercase text-white/45">
              기록관리 제품군
            </span>
            {SUITE.map((s) => (
              <a
                key={s.href}
                href={s.href}
                className="text-[12.5px] text-white/60 hover:text-white underline-offset-4 hover:underline inline-flex items-center min-h-11 sm:min-h-0"
              >
                {s.name}
              </a>
            ))}
          </div>

          <div ref={brandRef} className="py-12 lg:py-14">
            <p className="font-mono text-[10px] tracking-[0.18em] uppercase text-white/40 mb-4">
              Colophon · 2005 — 2025
            </p>
            <h3 className="heading-serif text-2xl sm:text-3xl text-white">{footerData.brand}</h3>
            <p className="text-xs text-white/50 leading-relaxed mt-4 max-w-xl">{footerData.address}</p>
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mt-8 pt-6 border-t border-white/10">
              <p className="text-xs text-white/50">{footerData.date}</p>
              <p className="font-mono text-[11px] text-white/40">
                © 2026 송창기 · 공공누리 제1유형 · v1.5.0 · 2026-12-11
              </p>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
}
