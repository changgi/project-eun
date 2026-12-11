'use client';

import ParallaxImage from '@/components/ui/ParallaxImage';
import SplitTextReveal from '@/components/ui/SplitTextReveal';
import { IMAGES } from '@/data/images';

export default function VideoSection() {
  return (
    <section className="relative">
      <ParallaxImage
        src={IMAGES.facilities.climbingWall}
        alt="은평 인공암벽장"
        speed={0.2}
        className="h-screen w-full"
        overlay
        overlayOpacity={0.5}
      >
        <div className="flex flex-col items-center justify-center h-screen px-6 text-center">
          <div className="bg-[#faf9f7] border border-[#e0ddd8] px-8 py-7 sm:px-12 sm:py-9">
            <SplitTextReveal
              text="도전과 성장의 20년"
              as="h2"
              className="heading-serif text-[clamp(1.8rem,4.6vw,3.4rem)] leading-[1.15] text-brand"
              splitType="words"
              stagger={0.08}
              duration={0.6}
            />
            <p className="font-mono text-[11px] tracking-[0.16em] uppercase text-brand-muted mt-4">
              Challenge &amp; Growth
            </p>
          </div>
        </div>
      </ParallaxImage>
    </section>
  );
}
