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
- **연혁 연도 축**(`#axis`, 2026-12-07) — 점 하나가 연혁 한 건입니다. 24개 점은 로빙 탭인덱스(첫 점만 `tabindex=0`)로 묶여 있어 `Tab` 한 번으로 축에 들어오고, `←/→`·`Home/End`로 점을 옮긴 뒤 `Enter/Space`로 해당 연혁 카드로 이동합니다. 이동하면 `#axisLive`(aria-live=polite)가 “날짜 제목 로 이동했습니다”를 읽어 주고, 그 점에 `aria-current="true"`가 붙습니다. 점의 시각 크기(9px)는 그대로 두고 `::before`로 히트 영역을 사방 8px 넓혀(≈25×25) WCAG 2.5.8 최소 타깃을 만족합니다. 모바일에서는 이미 44×44입니다.
- **단계·연대·주제 필터**는 `aria-pressed` 토글 버튼 그룹(`role="group"`)입니다. Next.js 쇼케이스의 `TimelineSection` 단계 탭은 2026-12-07부터 `role="tablist"`·`aria-selected`·`←/→·Home/End` 이동을 지원합니다.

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

- **연혁 검색 · 필터 · CSV** — 쇼케이스(`docs/index.html`)의 연혁 타임라인에 키워드 검색, 연대(4구간)·단계(5단계) 필터, UTF-8 BOM CSV 내려받기를 넣었습니다. 외부 CDN 없이 바닐라 JS로 처리하며, 검색어는 사건명·설명·날짜·단계 범위에 AND로 걸리고 일치 글자는 `<mark>`로 표시합니다. 각 칩의 숫자는 현재 조건의 일치 건수로 다시 계산됩니다. CSV는 `연번, 레코드번호, 단계, 연대, 날짜, 구분, 사건, 설명, 출처` 9열, BOM + CRLF로 엑셀 한글 깨짐을 막습니다(레코드번호는 인용문의 `EUN-REC-YYYYMMDD-NN`과 같은 값). 영문 모드에서는 머리글·사건·설명이 영문으로 나갑니다(`phaseLabel()`·`tt()`·`tdd()`).
- **연대별 분포 요약 바** — 연혁 상단에 4개 연대를 누적 막대 한 줄로 놓았습니다. 길이는 `flex-grow`(건수)로, 숫자는 막대 안, 건수·비중은 범례에 표시합니다. 검색·단계 조건은 반영하고 연대 필터는 빼고 그리므로, 어떤 연대가 비었는지 한눈에 남습니다. 막대·범례 클릭이 연대 필터와 같은 상태(`era`)를 토글합니다.
- **연혁 조사 보고서(.doc)** — Word 호환 HTML을 문자열로 만들어 BOM + `application/msword` Blob으로 내려받습니다. `@page WordSection1{size:210mm 297mm}`로 A4를 고정하고, 표는 `table-layout:fixed` + 백분율 `colgroup`을 씁니다. Word가 표 머리행(`thead`)을 페이지마다 반복하므로 24행 표가 2쪽에 걸쳐도 읽힙니다. 생성 중 `fetch`·`XMLHttpRequest`·`<img>`·폰트 요청이 없어 네트워크 요청 0건입니다(검증 스크립트 `work/project-eun-verify/verify-doc.js`가 Playwright `request` 이벤트로 확인).
- **시대 × 유형 100% 누적 분포** — `mixMatrix()`가 `match(e, {skipEra:true, skipType:true})`로 검색·단계 조건만 적용한 4×5 행렬을 만들고, 행마다 칸의 `flex-grow`를 건수로 주어 100% 누적 막대를 그립니다. 좁은 칸은 `scrollWidth`를 재어 비중 → 건수 순으로 숨겨 글자가 잘리지 않게 합니다. 칸 클릭은 `{era, type}` 조합을 토글하고, 범례 클릭은 유형 필터를 토글합니다.
- **종합 요약서(.doc)** — `buildSumDoc()`이 요약 전용 A4 문서를 만듭니다. 분포표·구성표·이정표 목록과 요약 문단(최다/최소 연대, 최다 유형, 이정표 수, 첫·마지막 이정표)은 모두 `filtered()` 결과에서 계산하며, 문장 틀은 `SUM_T.ko/.en`에 두어 언어 전환 시 문서 전체가 함께 바뀝니다. 문서번호는 `EUN-SUM-YYYY-MMDD-NNN`입니다. 미리보기용 `@media screen` A4 여백만 두고 Word 인쇄 규칙(`@page WordSection1`)은 그대로입니다.- **종합 요약서(.doc)** — `buildSumDoc()`이 요약 전용 A4 문서를 만듭니다. 분포표·구성표·이정표 목록과 요약 문단(최다/최소 연대, 최다 유형, 이정표 수, 첫·마지막 이정표)은 모두 `filtered()` 결과에서 계산하며, 문장 틀은 `SUM_T.ko/.en`에 두어 언어 전환 시 문서 전체가 함께 바뀝니다. 문서번호는 `EUN-SUM-YYYY-MMDD-NNN`입니다. 미리보기용 `@media screen` A4 여백만 두고 Word 인쇄 규칙(`@page WordSection1`)은 그대로입니다.
- **A4 1장 연구 브리핑(.doc)** — `buildBriefDoc()`이 `BRIEF_T.ko/.en` 문장 틀과 `filtered()` 결과로 한 장짜리 요약을 만듭니다. 핵심 수치 4칸, 연대별 분포표(합계·단계별 건수 한 줄), 주요 이정표 5건, 계산한 해석 3문장, 자료 전체 KCI 인용 1줄, 확인 사항 4개. `@page` 여백 12/14mm·본문 8.4pt·표 7.8pt로 고정하고 항목 수를 제한해 KO/EN 모두 A4 1쪽이며, `tests/func_test.py`가 생성 파일을 Chromium 인쇄로 다시 렌더해 쪽수를 셉니다. 문서번호는 `EUN-BRF-YYYY-MMDD-NNN`입니다.
- **온보딩 발표 대본(.doc)** — `buildOnbDoc()`이 `ONB.ko`·`ONB.en`의 문장 틀(단계별 핵심 포인트·발표 멘트·화면 문장·Q&A 10문항·20분 구성안·주석)과 `filtered()` 결과를 합쳐 발표 대본을 만듭니다. 단계별 기록 목록·이정표 수·KCI 출처(`kciLine()`)는 화면 조건에서 계산하므로 필터를 바꾸면 문서도 함께 바뀝니다. 결재란·머리말 표·`page-break-inside:avoid` 단계 블록까지 기존 공문서 서식(`tdSt`·`docTable`·`TH_ST`)을 그대로 씁니다. 문서번호는 `EUN-ONB-YYYY-MMDD-NNN`입니다.
- **연혁 기념일(.ics)** — `buildIcs()`가 `ICS_SET`(11건: 조례·창립·영업 개시·인증 5·전환점 3, 모두 매년 반복)을 RFC 5545 캘린더 문자열로 만듭니다. `icsFold()`가 UTF-8 옥텟을 세어 73옥텟에서 줄을 접고(문자 중간을 자르지 않음), 줄바꿈은 CRLF, BOM 없음, `VTIMEZONE Asia/Seoul`, 종일 일정(`VALUE=DATE`, `DTEND`는 다음 날), 창립기념일만 `VALARM -P1D`. `icsEsc()`가 역슬래시·세미콜론·쉼표·줄바꿈을 이스케이프합니다. 다운로드는 `text/calendar` Blob이며 외부 요청은 0건입니다.
- **문서번호와 KST** — `EUN-TL-YYYY-MMDD-NNN`(그날 생성 순번)과 `YYYY-MM-DD HH:MM (요일) KST`를 씁니다. KST는 `Date.now() + 9h`의 UTC 필드로 계산해 기기 시간대와 무관합니다.
- **인용 — KCI · BibTeX · RIS (2026-12-06)** — `kciLine()`·`bibEntry()`·`risEntry()`가 `TL` 한 건을 각 형식 문자열로 만들고, `citeTexts()`가 여러 건을 이어 붙입니다. `@misc{eunYYYYrecNN}` 키는 날짜+순번이라 24건에서 유일합니다. 인용문·파일은 전부 문자열 조작으로 만들어지며(Blob + `<a download>`), `.bib`/`.ris`는 UTF-8 BOM 없이, `.doc`와 달리 인코딩 문제가 없는 순수 텍스트입니다. 복사는 `navigator.clipboard.writeText()` → 실패 시 숨은 `<textarea>` + `document.execCommand("copy")` 폴백. 대화상자는 네이티브 `<dialog>.showModal()`(ESC·배경 클릭 닫기, 닫혀 있으면 `display:none`이라 감사 대상에서 빠짐)이며, `?lang=en` 전환 중에 열려 있으면 `refreshCiteIfOpen()`이 다시 그립니다.
- **레코드 앵커** — 목록 행에 `id="rec-N"`(N = 1부터)을 주고, 인용 URL은 `https://changgi.github.io/project-eun/#rec-N`입니다. 진입 시 `location.hash`를 정규식으로 읽어 `focusEvent()`로 그 행을 강조·스크롤합니다(필터에 가려졌으면 필터를 풀고 찾음). `.ev`에 `scroll-margin-top:100px`을 주어 고정 헤더에 가리지 않습니다.
- **핵심 키워드 칩** — `KWS` 30개(기관 16 · 인물 6 · 법령·제도 8)에 `{id, kind, ko, en, term}`을 두고, `haystack()`(한국어 제목·설명 + 영문 문구)에 `term`이 들어 있는지로 셉니다. `match(e, {skipQ:true})`로 검색어만 제외한 현재 조건의 건수를 칩에 표시하고, 0건이면 숨깁니다. 클릭은 `setQuery(term)` → 다시 클릭하면 해제(`kwActive`). 조건이 바뀔 때마다 `update()`가 `renderKeywords()`를 다시 부릅니다. 키워드 분류는 편집상 분류이며 공단 공식 분류가 아닙니다.
- **모바일 히어로 제목** — 390px에서 “은평구시설관리공단”이 ‘공단’ 앞에서 끊기던 문제를 해결했습니다. `text-[clamp(2.1rem,6.6vw,5.5rem)]`(기존 2.8rem/7vw)로 조정해 9자가 한 줄에 들어옵니다.
- **통계 카운트업** — 첫 통계가 0으로 남던 문제를 고쳤습니다. 초기값을 최종값으로 두고, 뷰포트 진입 시에만 0부터 애니메이션합니다. `prefers-reduced-motion`이면 애니메이션 없이 최종값을 유지합니다.
- **모바일 통계 배치** — 390px에서 3+1로 어긋나던 통계를 2×2 그리드로 정리했습니다.
- **패키지 이름** — `efmc-temp` → `project-eun`.
- **연대 슬라이더 (2026-12-06)** — 두 개의 `input[type=range]`(2005–2025, step 1)을 레일 위에 겹쳐 두었습니다. 입력 자체는 `pointer-events:none`이고 포인터는 `.sp-range`의 `pointerdown`에서 직접 처리합니다 — 누른 지점에서 가까운 손잡이를 고르고(같은 위치면 오른쪽이면 `to`), `setPointerCapture`로 잡아 `pointermove`마다 `spanValueAt()`으로 연도를 되계산해 `setSpan()`을 부릅니다. 그래서 두 손잡이가 겹쳐도 키보드·포인터 양쪽으로 되돌릴 수 있습니다. `touch-action:pan-y`로 세로 스크롤은 막지 않고, 포커스 시 손잡이에 `outline`을 줍니다. 채움 막대는 레일(양끝 손잡이 반지름 11px만큼 안쪽) 기준 `left/width` %로 그려 손잡이 중심과 정확히 맞습니다. `setSpan()`은 `state.{from,to}`를 쓰고, 구간이 연대 경계와 정확히 같으면 `state.era`를 그 연대로, 아니면 0으로 맞춥니다. `setEra()`는 반대로 기간을 연대 구간으로 옮깁니다.
- **기간 필터의 파급** — `match()`가 `state.from/to`를 함께 보며, `skipSpan` 옵션으로 연대별 분포·시대×유형 구성·연대 칩 카운트에서는 기간을 빼고 셉니다(다른 연대로 건너뛸 수 있게). 요약 바의 최장 공백은 `monthIdx()` 차이의 최댓값, 최다 주제는 `topTypeOf()`가 공동 1위를 `null`로 돌려 `3종 고루`로 표시합니다.
- **연대 비교표** — `eraRow(p, list, total)`가 건수·비중·주요·단계·첫/마지막 기록·연당·유형 구성을 한 행으로 만들고, `renderTable()`이 4행 + `tfoot` 합계를 그립니다. 연당은 `max(p.from, state.from) ~ min(p.to, state.to)` 햇수로 나눕니다. 표는 `.tb-scroll{overflow-x:auto}` 안에 두어 390px에서도 문서 가로 넘침을 만들지 않고(첫 네 열이 보이고 나머지는 옆으로 밀기), `caption` 대신 `aria-describedby`로 설명 문단을 연결했습니다.
- **비교표 CSV** — `buildTableCsv()`가 화면 표 9열 + 주제 5열 = 15열, 4연대 + 합계 행, 빈 줄 뒤 `조건·연도 범위·자료 기준·출처·생성·안내`를 씁니다. `csvCell()`로 RFC 4180 인용, BOM + CRLF는 기존 CSV와 동일합니다.
- **연구 요약 패키지(.zip)** — `zipStore(files)`가 무압축 ZIP을 직접 씁니다: `0x04034b50` 로컬 헤더(플래그 `0x0800` = UTF-8 파일명) + 데이터 + `0x02014b50` 센트럴 디렉터리 + `0x06054b50` EOCD. CRC32는 256엔트리 테이블로 계산하고, 문자열은 `TextEncoder`로 UTF-8 바이트화합니다. 라이브러리·CDN 의존성은 0이며, `.doc`·`.csv`는 각자의 BOM을 그대로 담아 압축을 풀자마자 Excel·Word에서 열립니다. 파일명은 한국어(영문 모드에서는 영문)이고 UTF-8 플래그가 서 있어 Windows·macOS 모두에서 깨지지 않습니다.
- **검증(2026-12-06)** — 기능 회귀 44/44, 신규 84/84(테스트: `work/project-eun-span/test_regress.py`·`test_new.py`), 디자인 17선 100.0 A+(넘침 0 · 오류 0 · 터치 174/174 · 대비 453/453).

## 9. 남은 개선 지점

1. 사이트의 타임라인은 한 번에 한 단계(5건)만 보여 줍니다. 전체 24건을 훑는 보기(누적 타임라인)를 추가하면 변천의 밀도를 더 잘 보여 줄 수 있습니다. — 쇼케이스 페이지의 타임라인 프리뷰가 이 방식의 예시입니다.
2. 외부 이미지(efmc.or.kr) 의존. 저장소 내부로 옮기면 외부 변경에 영향받지 않습니다.
3. GSAP 모션의 `prefers-reduced-motion` 전면 적용(현재 일부) — 축·탭 키보드 이동은 2026-12-07 반영.
