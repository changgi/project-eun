'use client';

import { useState, useRef, useLayoutEffect } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { gsap, ScrollTrigger } from '@/lib/gsap';
import { phases, timelineData } from '@/data/content';

export default function TimelineSection() {
  const [activePhase, setActivePhase] = useState(1);
  const headerRef = useRef<HTMLDivElement>(null);
  const timelineRef = useRef<HTMLDivElement>(null);

  const filteredItems = timelineData.filter((item) => item.phase === activePhase);

  useLayoutEffect(() => {
    if (!headerRef.current) return;

    const ctx = gsap.context(() => {
      gsap.from(headerRef.current!.children, {
        opacity: 0,
        y: 40,
        duration: 0.35,
        stagger: 0.1,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: headerRef.current,
          start: 'top 85%',
          toggleActions: 'play none none none',
        },
      });
    }, headerRef);

    return () => ctx.revert();
  }, []);

  useLayoutEffect(() => {
    if (!timelineRef.current) return;

    const ctx = gsap.context(() => {
      const items = timelineRef.current!.querySelectorAll('.timeline-item');
      if (items.length === 0) return;

      gsap.from(items, {
        x: -30,
        opacity: 0,
        duration: 0.5,
        stagger: 0.08,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: timelineRef.current,
          start: 'top 80%',
          toggleActions: 'play none none none',
        },
      });
    }, timelineRef);

    return () => ctx.revert();
  }, [activePhase]);

  return (
    <section id="timeline" className="py-28 lg:py-40 px-6 lg:px-12 bg-white">
      <div className="max-w-[1200px] mx-auto">
        {/* Section Header */}
        <div ref={headerRef} className="mb-16 lg:mb-20">
          <span className="text-[11px] font-medium tracking-[0.15em] uppercase text-brand-muted block mb-4">
            HISTORY
          </span>
          <h2 className="heading-serif text-[clamp(2rem,4vw,3.5rem)] text-brand">
            연혁
          </h2>
        </div>

        {/* Phase Filters — text tab style (키보드 ←/→ · Home/End 지원) */}
        <div
          role="tablist"
          aria-label="연혁 단계"
          className="flex flex-wrap gap-6 mb-14 border-b border-surface-border"
          onKeyDown={(e) => {
            const keys = ['ArrowLeft', 'ArrowRight', 'Home', 'End'];
            if (!keys.includes(e.key)) return;
            e.preventDefault();
            const idx = phases.findIndex((p) => p.id === activePhase);
            let next = idx;
            if (e.key === 'ArrowLeft') next = (idx - 1 + phases.length) % phases.length;
            if (e.key === 'ArrowRight') next = (idx + 1) % phases.length;
            if (e.key === 'Home') next = 0;
            if (e.key === 'End') next = phases.length - 1;
            setActivePhase(phases[next].id);
            document.getElementById(`timeline-tab-${phases[next].id}`)?.focus();
          }}
        >
          {phases.map((phase) => {
            const isActive = activePhase === phase.id;
            return (
              <button
                key={phase.id}
                id={`timeline-tab-${phase.id}`}
                role="tab"
                aria-selected={isActive}
                aria-controls="timeline-panel"
                tabIndex={isActive ? 0 : -1}
                onClick={() => setActivePhase(phase.id)}
                className="relative pb-3 pt-2 min-h-11 text-[13px] font-medium transition-colors duration-200 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-[#222222]"
                style={{
                  color: isActive ? '#222222' : '#6b6560',
                }}
              >
                {phase.label}
                {/* Active underline */}
                <span
                  className="absolute bottom-0 left-0 right-0 h-px transition-opacity duration-200"
                  style={{
                    backgroundColor: '#222222',
                    opacity: isActive ? 1 : 0,
                  }}
                />
              </button>
            );
          })}
        </div>

        {/* Timeline */}
        <div
          id="timeline-panel"
          role="tabpanel"
          aria-labelledby={`timeline-tab-${activePhase}`}
          tabIndex={0}
          className="relative max-w-3xl focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-[#222222]"
        >
          {/* Vertical line */}
          <div className="absolute left-0 top-0 bottom-0 w-px bg-surface-border" />

          <AnimatePresence mode="wait">
            <motion.div
              key={activePhase}
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.25 }}
            >
              <div ref={timelineRef}>
                {filteredItems.map((item, i) => (
                  <div
                    key={`${item.phase}-${i}`}
                    className="timeline-item relative pl-8 pb-10 last:pb-0"
                  >
                    {/* Dot */}
                    <div
                      className="absolute left-0 top-1.5 -translate-x-1/2 rounded-full"
                      style={{
                        width: item.highlight ? '8px' : '6px',
                        height: item.highlight ? '8px' : '6px',
                        backgroundColor: item.highlight ? '#222222' : '#d4d0cb',
                      }}
                    />

                    <span className="text-[11px] font-medium text-brand-muted tracking-wide block mb-1">
                      {item.date}
                    </span>
                    <h4 className="text-base font-medium text-brand mb-1">
                      {item.title}
                    </h4>
                    <p className="text-[14px] text-brand-light leading-relaxed">
                      {item.desc}
                    </p>
                  </div>
                ))}
              </div>
            </motion.div>
          </AnimatePresence>
        </div>
      </div>
    </section>
  );
}
