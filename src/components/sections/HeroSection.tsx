'use client';

import CountUp from '@/components/ui/CountUp';
import { IMAGES } from '@/data/images';
import { heroData } from '@/data/content';

export default function HeroSection() {
  return (
    <section
      id="hero"
      className="relative bg-surface-bg border-b border-surface-border pt-28 pb-14 lg:pt-36 lg:pb-20"
    >
      <div className="max-w-[1200px] mx-auto px-6 lg:px-12 grid lg:grid-cols-[1.12fr_.88fr] gap-12 lg:gap-16 items-end">
        {/* Copy */}
        <div>
          <p className="font-mono text-[10px] tracking-[0.2em] uppercase text-brand-muted">
            {heroData.badge} · Eunpyeong-gu Facility Management
          </p>

          <h1 className="heading-serif text-[clamp(1.75rem,3.7vw,3.6rem)] leading-[1.2] text-brand mt-6">
            <span className="block whitespace-nowrap">은평구시설관리공단</span>
            <span className="block text-brand-muted">기관변천사</span>
          </h1>

          <p className="text-[16px] text-brand-light leading-[1.85] max-w-[46ch] mt-7 whitespace-pre-line">
            {heroData.subtitle}
          </p>

          {/* Hairline stat row */}
          <div className="mt-12 pt-6 border-t border-surface-border grid grid-cols-2 sm:grid-cols-4 gap-x-6 gap-y-6">
            {heroData.stats.map((stat, i) => (
              <div key={i}>
                <div className="heading-serif text-[2rem] leading-none text-brand tabular-nums">
                  <CountUp end={stat.value} />
                  <span className="text-[13px] font-normal text-brand-muted ml-1">{stat.unit}</span>
                </div>
                <p className="font-mono text-[10px] text-brand-muted mt-2 tracking-[0.12em]">
                  {stat.label}
                </p>
              </div>
            ))}
          </div>
        </div>

        {/* Framed plate */}
        <figure className="relative">
          <div className="border border-surface-border bg-white p-2">
            <img
              width={1600}
              height={1200}
              src={IMAGES.hero.soccerField}
              alt="은평구립축구장 — 공단이 운영하는 체육시설"
              loading="eager"
              className="w-full aspect-[4/3] object-cover"
            />
          </div>
          <figcaption className="flex justify-between gap-4 font-mono text-[10px] text-brand-muted mt-2">
            <span>은평구립축구장</span>
            <span>사진 · 공단 공개 이미지</span>
          </figcaption>
        </figure>
      </div>
    </section>
  );
}
