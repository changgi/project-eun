# project-eun — 디자인 규칙 (DESIGN.md)

> 화면의 색 · 글꼴 · 간격 · 컴포넌트를 이 문서의 토큰만으로 정한다. 상세 점검은 `design-md` 스킬을 쓴다.
> 최종 갱신: 2026-12-25
> 원본 토큰: Next.js 앱 `src/app/globals.css`(`@theme`), 쇼케이스 `docs/index.html`(`:root`)

## 색 (Color)

따뜻한 무채색(warm neutral) 팔레트 하나만 쓰고, 강조는 굵기·여백·구리빛 한 줄로 만든다.

| 토큰 (`globals.css` @theme) | 값 | 쓰임 |
|---|---|---|
| `--color-warm-50` | `#faf9f7` | 종이 배경 (`--paper`, `theme-color`) |
| `--color-warm-100` | `#f5f3f0` | 보조 바탕 (`--surface-soft`, `--paper2`) |
| `--color-warm-200` | `#e8e5e1` | 헤어라인 (`--line`) |
| `--color-warm-300` | `#d4d0cb` | 경계선 (`--line2`) |
| `--color-warm-400` | `#a8a29e` | 보조 회색 (`--soft`) |
| `--color-warm-500` | `#78716c` | 캡션·내비 (`--muted`) |
| `--color-warm-600` | `#57534e` | 본문 보조 |
| `--color-warm-700` | `#44403c` | 본문 (`--body`) |
| `--color-warm-800` | `#292524` | 본문 진하게 (`--ink2`) |
| `--color-warm-900` | `#1c1917` | 제목 잉크 (`--ink`) |
| `--color-brand` | `#222222` | 앱 본문·버튼 바탕 |
| `--color-brand-light` | `#555555` | 앱 보조 글자 |
| `--color-brand-muted` | `#6b6560` | 보조 글자 — `#999` 에서 바꿔 본문 대비 4.5:1 확보 |
| `--color-surface-bg` | `#ffffff` | 앱 바탕 |
| `--color-surface-soft` | `#f5f3f0` | 앱 보조 바탕 |
| `--color-surface-muted` | `#ece9e4` | 앱 강조 바탕 |
| `--color-surface-border` | `#e0ddd8` | 앱 테두리 |

- 쇼케이스 `:root`: `--paper #faf9f7` · `--paper2 #f5f3f0` · `--paper3 #ece9e4` · `--ink #1c1917` · `--ink2 #292524` · `--body #44403c` · `--muted #78716c` · `--soft #a8a29e` · `--line #e8e5e1` · `--line2 #d4d0cb`.
- 강조 한 색: `--copper #9a5b3c` · `--copper-d #7e472d` · `--copper-t #f3eae3` — 통계 라벨·강조 표시에만 쓴다. 시맨틱 오류·성공 팔레트는 없다(오류 화면이 없는 정적 문서 사이트).
- 셀렉션 `rgba(34,34,34,.1)` / `#e6d9cd`. 그라데이션 배경·강한 그림자는 쓰지 않는다 — 액자(`figure.shot`)와 헤어라인으로 구분한다.

## 글꼴 (Font)

- 본문 산세리프 `--font-sans`: `'Pretendard Variable', 'Pretendard', system-ui, -apple-system, sans-serif` — `public/fonts/pretendard-var.woff2`(가변 100–900, SIL OFL 1.1) 자체 호스팅.
- 제목 세리프 `--font-serif`: `'Noto Serif KR', Georgia, serif` — `public/fonts/noto-serif-kr-var.woff2`(가변 100–900). `.heading-serif`·`.serif` 는 `letter-spacing: -0.02em`, 굵기 400~600.
- 숫자·라벨 모노: `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`, `font-variant-numeric: tabular-nums`.
- 크기 단계: 본문 `16px / line-height 1.75`(쇼케이스 1.78), 리드 `15px / 1.9`, 아이브로 `11px / letter-spacing .18em / uppercase`, 통계 숫자 `clamp(24px, 2.6vw, 34px)`, 히어로 H1 `clamp(30px, 3.6vw, 46px) / 1.32`(모바일 `clamp(27px, 7.6vw, 34px)`), 앱 H1 `3.6rem`.
- 타이포 위계: H1/본문 ≥ 1.6:1 (46px / 15px = 3.07:1). 폰트는 CDN 없이 `public/fonts`·`docs/fonts` 에서만 받는다(외부 요청 0).

## 간격 (Spacing)

- 간격은 **4px · 8px 배수**만 쓴다(Tailwind v4 기본 스케일).
- 콘텐츠 폭 `--max: 1120px`, `.wrap` 좌우 `30px`(≤760px 에서 `18px`). 고정 헤더 기준 `scroll-padding-top: 82px`.
- 섹션 세로 리듬: 히어로 `padding: 64px 0 0`(모바일 38px), 그리드 간격 `52px`(모바일 30px), 통계 칸 패딩 `22px 6px 24px`, 구분선 `.section-divider` `1px × 60px`.
- 모서리: 컨트롤 `4px`, 칩·태그 `2px` — 둥근 버블(8px 이상)은 쓰지 않는다.
- 터치 타겟은 최소 **44×44px**(390px 기준 충족률 100%). 축 점처럼 시각 크기가 작은 요소는 `::before` 히트 영역으로 넓힌다.

## 컴포넌트 (Component)

- **버튼** — `.cta`: 바탕 `--ink #1c1917`, 글자 `#faf9f7`, `border-radius: 4px`, `padding: 9px 15px`, `font-size: 12.5px`, `font-weight: 600`, hover `#000`. 보조 `.cta.ghost`: 투명 바탕 + `1px solid var(--line2)`, hover `--paper3` 바탕 + `--ink` 테두리. 전환 `0.16s`.
- **필터 칩 · 탭** — `aria-pressed` 토글 버튼 그룹(`role="group"`), 타임라인 단계 탭은 `role="tablist"`·`aria-selected`·`←/→ · Home/End`. 선택 상태는 진한 잉크, 비선택은 `--muted`.
- **카드 · 표** — 연혁 카드는 `1px solid var(--line)` 헤어라인 + 흰 바탕. 표는 `.tb-scroll{overflow-x:auto}` 안에 두어 390px 가로 넘침 0. 사진은 `figure.shot`(1px 테두리 · 8px 패딩) 액자.
- **대화상자** — 인용 모달은 네이티브 `<dialog>.showModal()`(ESC·배경 클릭 닫기). 복사 버튼은 `navigator.clipboard` → 실패 시 숨은 `<textarea>` 폴백.
- **앱 컴포넌트** — `src/components/ui/` 의 `CountUp` · `ParallaxImage` · `SplitTextReveal` · `MagneticButton` · `Card3D` · `ParticleCanvas`; 섹션은 `src/components/sections/` 의 Hero · Overview · Timeline · Gallery · Leaders · Business · Video · Features.
- 상태: 기본 · 마우스 올림(`hover`) · 초점(`outline`) · 눌림(`active`) · 비활성(0건이면 내보내기 버튼 `disabled`). 오류 상태 UI 는 백엔드가 없어 없다.

## 접근성 (Accessibility)

- **명도 대비 WCAG AA 4.5:1** — 쇼케이스 대비 351/351(100%) · AI 디자인 17선 감사 100/100(A+) · 1920×1080 / 390×844. 보조 회색 `#999` → `#6b6560` 변경으로 본문 대비를 확보했다.
- **키보드** — 연혁 연도 축은 로빙 탭인덱스(첫 점만 `tabindex=0`)로 `Tab` 1회 진입 → `←/→`·`Home/End` → `Enter/Space`, `#axisLive`(`aria-live=polite`)가 이동을 읽는다. 현재 점에는 `aria-current="true"`.
- **모션** — `prefers-reduced-motion: reduce` 에서 애니메이션 161→0 · 레이아웃 전환 0(막대는 `transform: scaleX`). `html, body { touch-action: manipulation }`. 전환은 0.3초 이하.
- **터치** — 390px 44×44 충족률 100%(121개), 연도 축은 44px 가로 스크롤 스트립.
- **의미 구조** — `section` · `ol` · `figure` · `aria-describedby`, 모든 이미지 `alt`, 새 창 링크 `target="_blank" rel="noopener"`.
- **폐쇄망** — 폰트 자체 호스팅, 외부 요청 0(링크 이동 제외). 상세 `docs/OFFLINE_LOCAL_SLLM.md`.
