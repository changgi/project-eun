# 은평구시설관리공단 기관변천사

> **공공기관 담당자의 연혁·기관사 정리: 손으로 3~5일 → 브라우저 한 장.**
> 연혁 검색 6.1ms · 단계 필터 6.6ms · 인용 3형식 · A4 1장 보고서(.doc) 2.3초 · 회귀 테스트 23/23 통과

### 공공 실무자가 먼저 묻는 세 가지 — 이 사이트의 답

| 실무자의 걱정 | Before | After (기관변천사) |
|---|---|---|
| **① 인수인계 제로** — 담당자가 바뀌면? | 연혁 파일과 서식이 담당자 PC·개인 드라이브에 흩어져 발령과 함께 끊긴다 | **서버·DB·빌드 없이 `docs/` 폴더 하나** — 내부 웹서버에 올리면 URL 클릭 한 번으로 열린다. 연혁 원본은 `content.ts`(한 파일)에 남아, 다음 담당자가 열어 고치면 화면·CSV·보고서가 함께 바뀐다 |
| **② 망분리·예산 0원** — 외부 CDN·유료 서비스 없이 되나? | 웹폰트·차트 라이브러리를 CDN에서 받아 망분리에서 깨지고, 호스팅 비용이 붙는다 | **외부 요청 0**: 폰트까지 자체 호스팅(woff2 2종)했고, 검색·인용·`.doc`·`.zip` 생성이 모두 브라우저 안에서 끝난다. 비용은 0원(정적 페이지) |
| **③ 실패 방지** — 감사·민원에서 틀리면? | 생성형 AI가 연혁을 그럴듯하게 지어내고, 출처 없는 날짜가 보고서에 들어간다 | 연혁·날짜·직함은 **공개 자료에 있는 값만** 옮겨 적고, 없는 항목은 비워 둔다(추정 금지). 인용은 KCI·BibTeX·RIS 3형식으로 출처를 남기고, 문서마다 기준일(2026-04-08)을 출력한다. 모델은 문장 다듬기에만 쓴다 |

주차장·체육시설·공공시설을 관리하던 은평구시설관리공단이 구청사·보건소·하천·공원·박물관까지 맡게 되기까지, **20년의 기관변천사를 스크롤 서사와 타임라인으로 읽는 인터랙티브 웹사이트**입니다. Next.js 16 App Router 위에 GSAP ScrollTrigger와 Framer Motion을 얹었고, 모든 문구·연혁은 정적 데이터 한 곳(`src/data/content.ts`)에서 관리합니다.

| 구분 | 주소 |
|---|---|
| 🌐 **라이브 사이트 (Vercel)** | <https://project-eun.vercel.app> |
| 📚 **쇼케이스 · 문서 (GitHub Pages)** | <https://changgi.github.io/project-eun/> |
| 🧭 프로젝트 문서 | [docs/PROJECT.md](docs/PROJECT.md) |
| 🛠 기술 문서 | [docs/TECHNICAL.md](docs/TECHNICAL.md) |
| 📊 실측 | [docs/BENCHMARK.md](docs/BENCHMARK.md) |
| 🔒 망분리 | [docs/OFFLINE_LOCAL_SLLM.md](docs/OFFLINE_LOCAL_SLLM.md) |

![첫 화면](docs/assets/hero.jpg)

---

## 10초 요약 — 공공기관 연혁·기관사 정리

기관은 홈페이지·백서·기념사업·감사 대비로 **연혁과 기관사**를 정리해야 합니다. 지금은 담당자가 문서·사진·옛 홈페이지를 뒤져
연표를 만들고, 보고서 서식을 손으로 맞춥니다. 이 사이트는 그 일을 **브라우저 한 장**으로 바꿉니다(서버·DB 없음).

| 담당자가 하던 일 | Before (손으로) | After (이 페이지) | 다른 기관에도 |
|---|---|---|---|
| 연혁 찾기 | 문서·사진 뒤져 연표 작성 | 키워드 검색 **6.1ms** · 5단계 필터 6.6ms | `content.ts` 한 곳에 연혁만 넣으면 그대로 |
| 근거·출처 달기 | 출처 표기를 손으로 | 인용 1클릭 3형식(KCI · BibTeX · RIS) · `.bib/.ris` 일괄 | 인용 형식 고정, 기관명만 교체 |
| 보고·결재 | 워드 서식 맞추기(20~30분, 추정) | A4 1장 브리핑`.doc` **2.3초** · 회의록·요약서·패키지 | 부서 서식은 문서 생성기 한 곳에서 수정 |

- **검증** — 회귀 테스트 **23/23 통과**(KO/EN · 내보내기 6종 · 1920/390 넘침 0 · 콘솔 오류 0)
- **숫자** — [docs/BENCHMARK.md](docs/BENCHMARK.md)에 표본·조건·한계와 함께 적었습니다('Before'는 추정이라고 표시). 검색·분류 모델의 정확도(precision·recall)는 주장하지 않습니다 — 규칙 기반 부분일치 검색이라 그 지표가 의미를 갖지 않습니다
- **망분리** — 폰트까지 자체 호스팅(CDN 0) · 서버 없음 · 문서 생성도 브라우저 안. 초안이 필요하면 이 PC의 로컬 sLLM(Ollama · vLLM · EXAONE/Gemma · 127.0.0.1)로. [docs/OFFLINE_LOCAL_SLLM.md](docs/OFFLINE_LOCAL_SLLM.md)

---

## 브랜치 운영 (중요)

이 저장소는 **두 브랜치가 서로 다른 배포면을 담당**합니다. 한쪽만 고치면 다른 쪽이 낡은 채로 남습니다.

| 브랜치 | 담당 | 트리거 |
|---|---|---|
| **`main`** | **원본·기준 브랜치** · GitHub Pages(`/docs`, `project-eun.archives.ai.kr`) | Pages 빌드 |
| `master` | Vercel prebuilt 배포 전용 — `.github/workflows/deploy-prebuilt.yml`이 `push: branches: [master]` | Vercel 배포 |

- **모든 변경은 `main`에서** 만들고, 배포할 때 `master`로 머지합니다(`git checkout master && git merge main`). 두 브랜치의 트리는 항상 같아야 합니다.
- `master`를 Pages 소스로 바꾸면 `docs/CNAME`·최신 쇼케이스가 빠져 도메인·문서가 깨집니다. Pages 소스는 `main` / `docs`로 유지하세요.
- 2026-12-06까지 `master`가 낡은 `docs/` 사본(주제별 줄 이전 버전, `CNAME` 없음)을 들고 있었고, 2026-12-07 `main`과 동기화했습니다.


> GitHub Pages 쇼케이스(`docs/index.html`)에는 **단계별 연혁 타임라인 프리뷰**(24건 · 5단계, 연도 축에서 항목으로 바로 이동)와 함께 **키워드 검색·연대/단계/주제 필터·UTF-8 BOM CSV 내려받기**, **연대별 분포 바와 시대×유형 100% 누적 분포**, **기관·인물·법령 핵심 키워드 칩**(누르면 즉시 검색, 조건별 건수), **1클릭 3형식 인용(KCI · BibTeX · RIS)** 과 **.bib/.ris 일괄 내려받기**, **두 시기 비교 패널**(연혁 카드 두 건의 배경·성과·전환점)과 **두 시기 비교 조사 보고서(.doc)**, 지금 조건의 건수·분포·주요 이정표를 추린 **종합 요약서(.doc)**, 심사·공유용 **A4 1장 연구 브리핑(.doc)**, **한국어/영어 전환(KO·EN — 화면과 CSV·문서 내보내기 모두)** 이 있습니다. 엑셀에서 바로 열람할 수 있습니다.

---

## 무엇을 담았나

| 섹션 | 내용 |
|---|---|
| Hero | 설립 이후 20년 · 역대 이사장 8대 · 주차면 1,271면 · 체육시설 6개 |
| 기관 개요 | 설립 근거(2005.8.10 조례) · 법인 설립(2006.8.22) · 소재 · 홈페이지 |
| 연혁 | 2005~2025, **24건을 5단계**(설립 · 확장 · 인증 · 고도화 · 현재)로 구분 · 검색/필터(연대·단계·주제) · 기관·인물·법령 키워드 칩 · 분포(연대 · 시대×유형) · 인용(KCI·BibTeX·RIS, .bib/.ris) · 두 시기 비교 · 조사 보고서·종합 요약서 · A4 연구 브리핑(.doc) · CSV |
| 갤러리 | 체육센터·수영장·축구장·암벽장 등 시설 사진 10장 |
| 역대 이사장 | 초대 임상묵 ~ 제8대 정희석(현직) |
| 사업현황 | 주차 · 체육 · 시설관리 3개 영역 |
| 특징 | 관리 범위 확대 · 조직 내부화 · 인증 체계 · 사회서비스 진입 |

---

## 프로젝트 구조

```
project-eun/
├── src/
│   ├── app/
│   │   ├── layout.tsx          # 메타데이터 · 폰트(Pretendard, Noto Serif KR)
│   │   ├── page.tsx            # ClientApp 렌더
│   │   └── globals.css         # 디자인 토큰(warm neutral) · 모션 키프레임
│   ├── components/
│   │   ├── ClientApp.tsx       # 섹션 조립
│   │   ├── layout/             # Navigation · Footer · ScrollProgress
│   │   ├── sections/           # Hero · Overview · Timeline · Gallery · Leaders · Business · Video · Features
│   │   └── ui/                 # CountUp · ParallaxImage · SplitTextReveal · MagneticButton · Card3D · ParticleCanvas …
│   ├── data/
│   │   ├── content.ts          # 모든 문구·연혁·인사·사업 데이터
│   │   └── images.ts           # 시설 이미지 URL
│   ├── hooks/                  # useInView · useMagneticEffect · useScrollDirection
│   └── lib/                    # gsap 등록 · 유틸
├── docs/                       # GitHub Pages 쇼케이스 + 문서
└── .github/workflows/          # deploy-prebuilt.yml (Vercel prebuilt 배포)
```

---

## 실행

```bash
npm install
npm run dev        # http://localhost:3000
npm run build      # 프로덕션 빌드
npm run lint
```

Node 20 이상을 권장합니다. 환경변수는 필요하지 않습니다(완전 정적 데이터).

---

## 🚦 게이트 (자기시험 · 문서 수치)

```bash
python3 tests/test_security.py               # 보안 회귀 시험 8개 (표준 라이브러리만 — CI 에서 그대로 실행)
python3 scripts/gate_selftest.py             # 게이트 자기시험 — 결함을 넣어 실제로 멈추는지(4케이스)
python3 scripts/verify_doc_sync.py --gate    # 문서–코드 수치 동기화 — 지난 값이 현재 주장으로 남으면 실패
```

`scripts/gate_selftest.json` 이 `python3 tests/test_security.py`(docs/index.html 의 HTML 이스케이프 · ?q= 연계 링크 인코딩 · ?q= 제어문자/120자 정리)를 결함 주입 대상으로 삼는다(esc() 이스케이프 제거 · encodeURIComponent 제거 · 120자 제한 제거).
문서 수치는 `scripts/doc_sync_facts.json`(연혁 24건 · 5단계 · 시설 사진 10장)을 저장소 실물과 대조한다.

---

## 콘텐츠 수정

연혁·문구·인사 정보는 전부 `src/data/content.ts`에 있습니다.

```ts
// 연혁 한 건 추가
{ phase: 5, date: "2026. 3. 1", title: "새 사업 개시",
  desc: "설명 한 줄", highlight: true },

// 단계 라벨
{ id: 5, label: "5단계 현재 (2018~)" }
```

- `highlight: true`는 타임라인에서 강조점(진한 점)으로 표시됩니다.
- 사진은 `src/data/images.ts`의 URL을 바꾸면 됩니다. 현재는 공단 공개 이미지(efmc.or.kr)를 직접 참조합니다.
- 색·타이포는 `src/app/globals.css`의 `@theme` 토큰에서 바꿉니다.

---

## 배포

| 경로 | 설명 |
|---|---|
| Vercel | <https://project-eun.vercel.app> — `master` push 시 `.github/workflows/deploy-prebuilt.yml`이 GitHub Actions에서 빌드하고 `vercel deploy --prebuilt`로 업로드합니다(Vercel 빌드 CPU 미사용). |
| GitHub Pages | `main` 브랜치 `/docs` 디렉터리를 그대로 게시합니다. 기본 개발 브랜치는 `master`이고, `main`은 Pages 게시용 미러입니다. 문서를 고친 뒤에는 `git push origin master:main`으로 반영합니다. |

GitHub Actions에 필요한 secret은 `VERCEL_TOKEN` 하나입니다(`VERCEL_ORG_ID`·`VERCEL_PROJECT_ID`는 워크플로에 상수로 들어 있음).

---

## 디자인 · 접근성 기준

쇼케이스(`docs/index.html`)는 「AI 디자인 17선」 자동 감사(`scripts/design_17_audit.py`, 1920×1080 · 390×844)에서 **100/100 (A+)** 를 기록합니다.

| 항목 | 기준 | 처리 |
|---|---|---|
| ① 가로 넘침 | 390px 넘침 0 | 넘침 0px |
| ② 오류 | 콘솔·페이지 오류 0 | 오류 0건 |
| ③ 타이포 위계 | H1/본문 ≥ 1.6:1 · 본문 14.5~16px | H1 46px / 본문 15px (3.07:1) |
| ④ 푸터 | 링크·출처·저작권·버전 | 3열 푸터 — 바로가기 5개 · 출처·라이선스 · © 2026 · v1.0.0 |
| ⑤ 모션 | `prefers-reduced-motion` 실제 감축 · GPU 친화 | 애니메이션 161→0 · 레이아웃 전환 0개(막대는 `transform:scaleX`) |
| ⑥ 터치 타겟 | 390px 44×44 | 충족률 100% (121개) — 축은 44px 가로 스크롤 스트립 |
| ⑦ 명도 대비 | WCAG AA 4.5:1 | 통과 351/351 (100%) |

색은 `--body`/`--muted`/`--soft` 3단 회색으로 위계를 유지하면서 모두 AA 대비 위에 두었습니다.

---

## 🔗 다른 기록관리 도구로 이어서 분석 (?q=)

검색창에 넣은 말을 그대로 3도구에 넘깁니다. 주소에 `?q=<검색어>` 를 붙이면 이 사이트도 검색어를 자동 적용하고,
결과 아래 **「이어서 분석」** 줄에서 같은 검색어로 다음 도구를 한 번에 엽니다.

| 도구 | 여는 주소 |
|---|---|
| ⚖️ 법령·조문 챗봇 | `https://archives-law-chatbot.onrender.com/?q=<검색어>` |
| ⏱️ 보존기간 판정 | `https://archive-bm-tools-web.archives.ai.kr/promo/?q=<검색어>` |
| 🏛️ NARA 사례 검색 | `https://nara-ai-project.archives.ai.kr/?q=<검색어>` |

검색어는 화면에 `textContent` 로만 쓰고 링크는 `encodeURIComponent` 로 만듭니다(HTML·스크립트 주입 차단, 120자 제한).
모든 페이지 오른쪽 아래에는 제품군 공통 내비게이션(`hub/hub-nav.js`, G1)이 붙습니다.

## 출처와 기준

- 연혁·인사·사업 정보: 은평구시설관리공단이 공개한 자료 (사이트 작성 기준일 **2026-04-08**)
- 시설 사진: 은평구시설관리공단 공개 이미지
- 공개 자료에 없는 항목은 비워 두었습니다 — 예: 제6대 이사장 재임 기간, 2019~2024년 연혁.
- 이 저장소는 공단의 공식 사이트가 아니라, 공개 자료를 바탕으로 만든 **기관변천사 시각화 프로젝트**입니다.
