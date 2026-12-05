# 기술 문서 — project-eun

## 1. 스택

| 계층 | 사용 | 버전 |
|---|---|---|
| 프레임워크 | Next.js (App Router) | 16.2 |
| UI | React · TypeScript | 19.2 · 5 |
| 스타일 | Tailwind CSS | 4 (`@import "tailwindcss"` + `@theme`) |
| 모션(A) | GSAP + ScrollTrigger | 3.14 |
| 모션(B) | Framer Motion | 12 |
| 폰트 | Pretendard Variable · Noto Serif KR | CDN |

백엔드·데이터베이스가 없습니다. 모든 콘텐츠는 빌드 시점의 정적 데이터이며, Vercel이 정적 페이지로 제공합니다.

## 2. 렌더링 구조

```
app/page.tsx
└─ ClientApp (client)
   ├─ Navigation        (고정 헤더 · 스크롤 방향 감지)
   ├─ main
   │  ├─ HeroSection      배경 이미지 + 카운트업 + 스태거 등장
   │  ├─ OverviewSection  설립 근거 카드
   │  ├─ TimelineSection  단계 탭 + 세로 타임라인
   │  ├─ GallerySection   시설 사진 그리드
   │  ├─ LeadersSection   역대 이사장
   │  ├─ BusinessSection  사업 탭
   │  ├─ VideoSection     영상 영역
   │  └─ FeaturesSection  특징 4항목
   └─ Footer
```

페이지 전체가 클라이언트 컴포넌트로 묶여 있는 이유는 GSAP ScrollTrigger가 DOM 측정과 스크롤 이벤트를 필요로 하기 때문입니다. 콘텐츠가 정적이고 양이 적어, 서버 렌더링 이점보다 모션 일관성을 택했습니다.

## 3. 모션 설계

두 라이브러리를 역할로 나눕니다.

- **GSAP + ScrollTrigger** — 스크롤 위치에 종속된 등장. 섹션 헤더 스태거, 타임라인 항목의 좌측 슬라이드 인, 패럴랙스 이미지.
- **Framer Motion** — 상태 전환과 제스처. 단계 탭 전환 시 `AnimatePresence`로 목록 교체, 버튼·카드의 hover/tap.

```tsx
// TimelineSection — 단계가 바뀔 때마다 항목을 다시 등장시킨다
useLayoutEffect(() => {
  const ctx = gsap.context(() => {
    gsap.from(items, { x: -30, opacity: 0, duration: .5, stagger: .08, ease: 'power3.out',
      scrollTrigger: { trigger: timelineRef.current, start: 'top 80%' } });
  }, timelineRef);
  return () => ctx.revert();   // 정리하지 않으면 탭 전환마다 트리거가 누적된다
}, [activePhase]);
```

`gsap.context()`와 `ctx.revert()`는 필수입니다. 컴포넌트가 다시 렌더될 때 이전 트리거가 남아 있으면, 항목이 사라진 뒤에도 애니메이션이 실행되어 화면이 비는 현상이 생깁니다.

## 4. 디자인 토큰

`src/app/globals.css`의 `@theme`에 정의합니다.

```css
--color-warm-50: #faf9f7;   /* 배경 */
--color-warm-200: #e8e5e1;  /* 보더 */
--color-brand: #222222;     /* 본문·제목 */
--color-brand-muted: #999999;
--font-sans: 'Pretendard Variable', system-ui, …;
--font-serif: 'Noto Serif KR', Georgia, serif;
```

제목은 세리프(`heading-serif`), 본문은 산세리프입니다. 색은 무채색 계열만 쓰고, 강조는 굵기와 여백으로 만듭니다.

## 5. 성능

- 이미지는 `next/image` 대신 `<img>` + `loading` 속성을 사용합니다(외부 도메인 이미지 최적화 회피). 첫 화면 이미지만 `loading="eager"`.
- 폰트는 CDN 스타일시트 두 개로 제한하고, `display=swap`으로 텍스트 지연을 막습니다.
- 스크롤 리스너는 `useScrollDirection` 훅에서 `passive`로 등록하고, 상태 변경은 방향이 바뀔 때만 합니다.
- 파티클·캔버스 계열 컴포넌트는 뷰포트에 들어올 때만 초기화합니다.

## 6. 접근성

- 모든 섹션은 시맨틱 태그(`section`, `ol`, `figure`)로 구성했습니다.
- 모션은 `prefers-reduced-motion`에서 끌 수 있어야 합니다. GSAP 호출을 조건부로 감싸는 것이 다음 과제입니다(현재 일부만 적용).
- 탭 UI는 `aria-selected`·키보드 이동을 지원하지 않습니다. 접근성 보강 시 `role="tablist"`로 바꾸는 것이 우선입니다.

## 7. 배포

```
push (master)
  └─ GitHub Actions: deploy-prebuilt.yml
       ├─ vercel pull --environment=production
       ├─ vercel build --prod          (빌드 = Actions, Vercel 빌드 머신 미사용)
       ├─ vercel deploy --prebuilt --prod
       └─ 운영 도메인 HTTP 200 확인
```

Vercel 프로젝트의 Ignored Build Step을 “Don’t build anything”으로 두면 Git push 시 Vercel이 중복 빌드하지 않습니다.

GitHub Pages는 별도 경로입니다. `main` 브랜치의 `/docs`를 그대로 게시하며, `docs/index.html`은 빌드 도구 없이 열리는 단일 HTML입니다.

## 8. 2026-12 보강

- **연혁 검색 · 필터 · CSV** — 쇼케이스(`docs/index.html`)의 연혁 타임라인에 키워드 검색, 연대(4구간)·단계(5단계) 필터, UTF-8 BOM CSV 내려받기를 넣었습니다. 외부 CDN 없이 바닐라 JS로 처리하며, 검색어는 사건명·설명·날짜·단계 범위에 AND로 걸리고 일치 글자는 `<mark>`로 표시합니다. 각 칩의 숫자는 현재 조건의 일치 건수로 다시 계산됩니다. CSV는 `연번, 단계, 연대, 날짜, 구분, 사건, 설명, 출처` 8열, BOM + CRLF로 엑셀 한글 깨짐을 막습니다.
- **연대별 분포 요약 바** — 연혁 상단에 4개 연대를 누적 막대 한 줄로 놓았습니다. 길이는 `flex-grow`(건수)로, 숫자는 막대 안, 건수·비중은 범례에 표시합니다. 검색·단계 조건은 반영하고 연대 필터는 빼고 그리므로, 어떤 연대가 비었는지 한눈에 남습니다. 막대·범례 클릭이 연대 필터와 같은 상태(`era`)를 토글합니다.
- **연혁 조사 보고서(.doc)** — Word 호환 HTML을 문자열로 만들어 BOM + `application/msword` Blob으로 내려받습니다. `@page WordSection1{size:210mm 297mm}`로 A4를 고정하고, 표는 `table-layout:fixed` + 백분율 `colgroup`을 씁니다. Word가 표 머리행(`thead`)을 페이지마다 반복하므로 24행 표가 2쪽에 걸쳐도 읽힙니다. 생성 중 `fetch`·`XMLHttpRequest`·`<img>`·폰트 요청이 없어 네트워크 요청 0건입니다(검증 스크립트 `work/project-eun-verify/verify-doc.js`가 Playwright `request` 이벤트로 확인).
- **시대 × 유형 100% 누적 분포** — `mixMatrix()`가 `match(e, {skipEra:true, skipType:true})`로 검색·단계 조건만 적용한 4×5 행렬을 만들고, 행마다 칸의 `flex-grow`를 건수로 주어 100% 누적 막대를 그립니다. 좁은 칸은 `scrollWidth`를 재어 비중 → 건수 순으로 숨겨 글자가 잘리지 않게 합니다. 칸 클릭은 `{era, type}` 조합을 토글하고, 범례 클릭은 유형 필터를 토글합니다.
- **종합 요약서(.doc)** — `buildSumDoc()`이 요약 전용 A4 문서를 만듭니다. 분포표·구성표·이정표 목록과 요약 문단(최다/최소 연대, 최다 유형, 이정표 수, 첫·마지막 이정표)은 모두 `filtered()` 결과에서 계산하며, 문장 틀은 `SUM_T.ko/.en`에 두어 언어 전환 시 문서 전체가 함께 바뀝니다. 문서번호는 `EUN-SUM-YYYY-MMDD-NNN`입니다. 미리보기용 `@media screen` A4 여백만 두고 Word 인쇄 규칙(`@page WordSection1`)은 그대로입니다.
- **문서번호와 KST** — `EUN-TL-YYYY-MMDD-NNN`(그날 생성 순번)과 `YYYY-MM-DD HH:MM (요일) KST`를 씁니다. KST는 `Date.now() + 9h`의 UTC 필드로 계산해 기기 시간대와 무관합니다.
- **모바일 히어로 제목** — 390px에서 “은평구시설관리공단”이 ‘공단’ 앞에서 끊기던 문제를 해결했습니다. `text-[clamp(2.1rem,6.6vw,5.5rem)]`(기존 2.8rem/7vw)로 조정해 9자가 한 줄에 들어옵니다.
- **통계 카운트업** — 첫 통계가 0으로 남던 문제를 고쳤습니다. 초기값을 최종값으로 두고, 뷰포트 진입 시에만 0부터 애니메이션합니다. `prefers-reduced-motion`이면 애니메이션 없이 최종값을 유지합니다.
- **모바일 통계 배치** — 390px에서 3+1로 어긋나던 통계를 2×2 그리드로 정리했습니다.
- **패키지 이름** — `efmc-temp` → `project-eun`.

## 9. 남은 개선 지점

1. 사이트의 타임라인은 한 번에 한 단계(5건)만 보여 줍니다. 전체 24건을 훑는 보기(누적 타임라인)를 추가하면 변천의 밀도를 더 잘 보여 줄 수 있습니다. — 쇼케이스 페이지의 타임라인 프리뷰가 이 방식의 예시입니다.
2. 외부 이미지(efmc.or.kr) 의존. 저장소 내부로 옮기면 외부 변경에 영향받지 않습니다.
3. 단계 탭의 접근성(`role="tablist"`·키보드 이동)과 GSAP 모션의 `prefers-reduced-motion` 전면 적용.
