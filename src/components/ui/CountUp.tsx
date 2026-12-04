'use client';

import { useEffect, useRef, useState } from 'react';
import { useInView } from '@/hooks/useInView';

interface CountUpProps {
  end: number;
  duration?: number;
  className?: string;
}

export default function CountUp({
  end,
  duration = 2000,
  className = '',
}: CountUpProps) {
  // 최종값을 초기값으로 둡니다. 애니메이션이 실행되지 않는 환경(JS 지연,
  // IntersectionObserver 미지원, 스크린샷·크롤러)에서도 숫자가 0으로 남지 않습니다.
  const [count, setCount] = useState(end);
  const { ref, isInView } = useInView<HTMLSpanElement>({ threshold: 0.3 });
  const hasAnimated = useRef(false);

  useEffect(() => {
    if (!isInView || hasAnimated.current) return;
    hasAnimated.current = true;

    if (
      typeof window !== 'undefined' &&
      window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    ) {
      setCount(end);
      return;
    }

    const startTime = performance.now();
    setCount(0);

    const animate = (currentTime: number) => {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);

      // ease-out cubic
      const eased = 1 - Math.pow(1 - progress, 3);
      setCount(Math.round(eased * end));

      if (progress < 1) {
        requestAnimationFrame(animate);
      } else {
        setCount(end);
      }
    };

    requestAnimationFrame(animate);
  }, [isInView, end, duration]);

  return (
    <span ref={ref} className={className}>
      {count.toLocaleString()}
    </span>
  );
}
