---
name: verify
description: "project-eun 변경이 실제로 동작하는지 E2E로 확인한다. Next.js 빌드 → 서버 실행 → 실제 요청 → 쇼케이스 회귀·보안 시험 → 수치 목표 비교. 테스트·타입 검사만으로 통과라고 말하지 않는다."
---

# verify — 실제로 돌려서 확인한다

변경을 끝냈다고 말하기 전에 이 스킬을 쓴다. 절차와 수치는 같은 폴더의 `verify.recipe.json` 에 있다.

## 규칙

1. 레시피의 `build` → `launch` → `checks` 순서대로 **실제로 실행**한다. 단위 테스트 · 타입 검사만으로 대신하지 않는다.
2. 한 번에 돌리려면 저장소 루트에서:
   `python3 <ai-dev-toolkit>/skills/agentic-repo-standard/scripts/repo_standard.py run --project . --out .verify`
   (툴킷 경로는 실행 환경의 `ai-dev-toolkit` 위치다. 산출물 `.verify/` 는 커밋하지 않는다.)
3. **건너뜀(skip)은 통과가 아니다.** 서버가 안 떴거나 확인을 못 했으면 FAIL 로 보고한다. `skip_policy` 는 `"fail"` 이다.
4. `budgets` 의 숫자 목표(`ready_ms` ≤ 5000ms)를 넘으면 FAIL 이다. `ci_p90_minutes` 처럼 이 스킬이 직접 못 재는 목표는 `verify-report.json` 의 `unmeasured_budgets` 에 남고 통과로 세지 않는다 — 보고서에 **N/A(못 쟀음)** 로 적는다.
5. 실패하면 고치고 `checks` 를 다시 돌린다. 결과는 `verify-report.json` 에 남는다.

## 레시피가 하는 일

| 단계 | 명령 | 확인 |
|---|---|---|
| build | `npm ci --no-audit --no-fund` · `npm run build` | Next.js 16 프로덕션 빌드 |
| launch | `npm run start` → `http://127.0.0.1:3000/` | `ready_timeout_s` 60초 안에 HTTP 200 |
| checks · home-200 | `curl` → `http://127.0.0.1:3000/` | HTTP 200 |
| checks · home-title | `curl` 로 첫 화면 HTML | 제목에 «은평구시설관리공단» 이 있다 |
| checks · security-regression | `python3 tests/test_security.py` | 보안 회귀 8개 통과 |
| checks · gate-selftest | `python3 scripts/gate_selftest.py` | 결함 주입 4케이스 통과 |
| checks · doc-sync | `python3 scripts/verify_doc_sync.py --gate` | 연혁 24 · 단계 5 · 사진 10 일치 |
| checks · showcase-regression | `python3 tests/func_test.py` | KO/EN · 내보내기 · 넘침 0 · 23 / 23 통과 |

## 이 저장소의 실행 조건

- Node 20 이상(CI 는 Node 24). 이 워크스페이스의 격리 셸에서는 데이터 세그먼트 한도(2GB) 때문에 Node 24 로 `next build` 가 OOM 을 냈으므로 Node 22.14 로 돌렸다:
  `PATH=/workspace/.tools/node/bin:$PATH` · `NODE_OPTIONS="--max-old-space-size=1536"`.
- `tests/func_test.py` 는 Playwright(Chromium)가 필요하다. 브라우저가 없어 실행하지 못하면 그 확인은 FAIL 이며 통과로 세지 않는다.
- `npm run lint` 의 error 1건(`src/components/ui/CountUp.tsx` — `react-hooks/set-state-in-effect`)은 이 레시피 이전부터 있던 기존 오류다. verify 레시피의 게이트가 아니다.

## 수치 목표

`budgets` 는 레시피를 고칠 때만 바꾼다. 바꾸면 이유를 한 줄 적는다.
