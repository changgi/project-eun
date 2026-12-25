# project-eun — 위협 모델 (SECURITY.md)

> 위험을 재는 기준. 기능을 더할 때 **신뢰 경계**를 먼저 본다. 상세 감사는 `agent-guardrail-gate` 스킬을 쓴다.
> 최종 갱신: 2026-12-25

## 자산 (Assets)

- **공개 연혁 데이터** — 연혁 24건·5단계·역대 이사장·시설 사진 10장(`src/data/content.ts`, `docs/index.html` 의 `TL`). 모두 공개 자료에서 옮긴 값이며 비공개 데이터는 없다.
- **사이트 무결성** — 운영 주소 `https://project-eun.vercel.app`(Vercel prebuilt) · `https://project-eun.archives.ai.kr`(GitHub Pages, `docs/CNAME`) · `https://changgi.github.io/project-eun/`. 화면 문구·수치가 바뀌면 문서와 심사 자료가 틀어진다.
- **배포 비밀** — GitHub Actions 저장소 secret `VERCEL_TOKEN` 하나. `VERCEL_ORG_ID`·`VERCEL_PROJECT_ID` 는 비밀이 아닌 식별자다(워크플로 상수).
- **방문자 브라우저에 남는 것** — 언어 설정 `localStorage["eun-lang"]` 뿐(`en`·`ko`). 쿠키·계정·분석 도구·추적 픽셀 없음.
- **브라우저에서 생성되는 산출물** — CSV·`.doc` 4종·`.zip`·`.ics`. 방문자 PC 밖으로 나가지 않는다(생성·내려받기 중 네트워크 요청 0건).

## 행위자 (Actors)

| 행위자 | 무엇을 하는가 | 믿는 정도 |
|---|---|---|
| 기관 담당자 · 연구자 | 검색·필터·인용·문서 내려받기. `docs/` 를 내부 웹서버에 올려 폐쇄망에서 연다 | 정상 사용자 |
| 일반 방문자 | 공개 링크로 방문 | 정상 사용자 |
| 악의적 링크 작성자 | `?q=` · `?lang=` · `#rec-N` 에 값을 넣어 공유 | **믿지 않는다** |
| 외부 서비스 | Vercel(배포) · GitHub Actions/Pages · `changgi.archives.ai.kr/hub/hub-nav.js`(제품군 공통 내비) | 계약·자체 도메인. 단, 공급망은 점검 대상 |
| 잘못 움직이는 AI 에이전트 | 문서·코드 수정, 커밋·푸시 | 커밋 전 `verify` 와 비밀 검사를 거쳐야 한다 |

## 신뢰 경계 (Trust boundaries)

1. **URL → 화면** — `location.search` 의 `?q=`(검색어), `?lang=`(en/ko), `location.hash` 의 `#rec-N`. 전부 외부 입력이다.
   - `?q=` 는 제어문자(`\u0000-\u001f\u007f`) 제거 → 공백 정리 → `trim()` → `slice(0, 120)` 으로 자른 뒤 **`textContent` 로만** 쓴다(`xhQ.textContent`).
   - 이웃 도구 링크 3개는 `"q=" + encodeURIComponent(q)` 로 만들고 `xhHref()` 헬퍼를 거쳐 `href` 에 넣는다.
2. **데이터 → innerHTML** — 연혁·인사 데이터를 목록에 붙일 때는 `esc()` 가 `& < > "` 를 치환한다. `src/` 에는 `dangerouslySetInnerHTML` 이 없다.
3. **페이지 → 외부** — 문서 로드 시 부르는 외부 자산은 `docs/index.html` 의 `https://changgi.archives.ai.kr/hub/hub-nav.js`(`data-group="g2"`, `defer`) 하나다. 그 밖의 외부 주소는 눌렀을 때만 나가는 링크이며, 새 창 링크 12곳 모두 `rel="noopener"` 가 붙는다.
4. **GitHub Actions → Vercel** — `master` push 시 `VERCEL_TOKEN` secret 으로 빌드·배포한다. 토큰은 저장소에 없다.
5. **저장소 → 문서 산출물** — `.doc` · CSV · `.zip` · `.ics` 는 전부 문자열 조작 + Blob `<a download>` 로 만들고 외부 전송이 없다.

## 위협 (Threats · STRIDE)

| STRIDE | 이 제품에서 가장 위험한 위협 | 완화 | 회귀 시험 |
|---|---|---|---|
| **S**poofing | 이웃 도구 링크(`archives-law-chatbot.onrender.com` 등)를 사칭 주소로 바꿔치기 | 링크는 `xhHref()` 가 상수 주소 + 인코딩된 `q` 로만 만든다 | `test_handoff_links_set_href_through_helper` |
| **T**ampering | 연혁 데이터를 `innerHTML` 로 그리며 `<script>` 주입(XSS · CWE-79) | `esc()` 가 `& < > "` 치환, `src/` `dangerouslySetInnerHTML` 금지 | `test_esc_escapes_html_metacharacters` · `test_no_dangerously_set_inner_html` |
| **T**ampering | `?q=` 를 링크에 그대로 붙여 매개변수 주입(CWE-116) · 제어문자 · 긴 입력 | `encodeURIComponent` · 제어문자 제거 · 120자 제한 · `textContent` | `test_handoff_href_encodes_query` · `test_query_param_strips_control_chars_and_caps_120` · `test_handoff_query_shown_with_textcontent` |
| **R**epudiation | 문서에 출처·기준일이 없어 근거를 따질 수 없음 | 인용 3형식(KCI·BibTeX·RIS) · 문서번호 `EUN-…` · 자료 기준일 2026-04-08 · 기록번호 `EUN-REC-YYYYMMDD-NN` | `tests/func_test.py` (인용·BOM·문서번호) |
| **I**nformation disclosure | 개인정보·비밀키가 문서·워크플로에 섞임 | 공개 자료만 수록. 표준 문서·레시피·AGENTS 에 비밀 0(`repo_standard.py` RS-10) · `.env*` gitignore | `repo_standard.py lint` |
| **D**enial of service | 아주 긴 `?q=` 로 화면 정지 | 120자 상한 · 규칙 기반 배열 필터(24건) | `test_query_param_strips_control_chars_and_caps_120` |
| **E**levation of privilege | 의존성·외부 스크립트 공급망, `eval`·`new Function`·`document.write` | `npm ci` + `package-lock.json` 고정 · `eval` 계열 금지 정적 시험 · Vercel 토큰 최소 범위 | `test_no_dangerous_dom_apis` · `gate_selftest.py` |

- `scripts/gate_selftest.py` 가 `esc()` 제거 · `encodeURIComponent` 제거 · 120자 제한 제거 결함을 실제로 넣어 `tests/test_security.py` 가 0 이 아닌 코드로 멈추는지 4케이스로 확인한다(건너뜀 0).
- 알려진 한계: CSP(Content-Security-Policy) 헤더가 없다. 외부 스크립트는 `hub-nav.js` 하나뿐이며 자체 도메인(`changgi.archives.ai.kr`)에서 온다. 새 외부 스크립트를 더하지 않는다.

## 비밀 관리 (Secrets)

- 저장소에 키·토큰·비밀번호·개인정보를 커밋하지 않는다. 로컬 실행에 환경변수가 필요 없다(정적 데이터).
- 유일한 비밀은 GitHub Actions 저장소 secret **`VERCEL_TOKEN`** 이다. `VERCEL_ORG_ID`·`VERCEL_PROJECT_ID` 는 워크플로에 상수로 둔다(비밀이 아닌 식별자).
- `.env*` · `.vercel` · `*.pem` 은 `.gitignore` 에 있다. 비밀 값이 필요하면 `.env.local`(커밋 금지) 또는 GitHub secret 에 둔다.
- 커밋 전 점검: `repo_standard.py lint`(RS-10 비밀·개인정보 0) 와 `python3 tests/test_security.py`.

## 취약점 신고 (Reporting)

- **경로** — GitHub 저장소 `changgi/project-eun` 의 **Security → Report a vulnerability**(비공개 보안 신고). 공개 이슈에는 재현 방법 없이 연락처만 남긴다.
- **대응** — 접수 후 영업일 기준 3일 안에 확인을 회신하고, 7일 안에 수정 여부와 일정을 알린다.
- **범위** — `docs/index.html` 의 XSS·매개변수 주입·역탭내빙, `src/` 의 DOM 주입, 문서 생성물의 외부 전송, 배포 워크플로의 비밀 노출.
