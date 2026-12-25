# 주간 유지보수 (WEEKLY_MAINTENANCE.md)

> 매주 한 번, 사람이 아니라 **에이전트가 돌려도 되는** 점검 목록. 결과는 숫자로 적는다(예: "회귀 23/23 → 23/23").
> 규칙: 읽고 재는 것만 자동으로 한다. **커밋 · 푸시 · 배포 · 삭제는 사람의 승인 뒤에** 한다.
> 최종 갱신: 2026-12-25

## 체크리스트

- [ ] **죽은 코드(dead code)** — 아무도 부르지 않는 함수 · 파일 · 내보내기 목록과 줄 수 (`npm run lint` 의 warning 11건 중 `@typescript-eslint/no-unused-vars` 1건 포함; error 1건은 `src/components/ui/CountUp.tsx` 의 `react-hooks/set-state-in-effect` 로 기존부터 있음)
- [ ] **안 쓰는 의존성** — `package.json` 의 dependencies(framer-motion · gsap · next · react · react-dom)와 devDependencies 가 `src/` 에서 실제로 import 되는지 `grep -r "from \"" src` 로 확인
- [ ] **불안정 테스트(flaky)** — `python3 tests/func_test.py` 를 3번 돌려 결과가 바뀌는 검사 표시 (`tests/test_security.py` · `scripts/gate_selftest.py` 는 표준 라이브러리만)
- [ ] **CI 시간** — `deploy-prebuilt` 최근 실행 소요(최근 성공 55초 · 58초, 2026-12-19)와 지난주 대비 증감 (`gh run list -R changgi/project-eun`)
- [ ] **번들 · 저장소 용량** — `npm run build` 의 `.next` 산출물 크기, `docs/index.html` 크기(376,366 바이트 · 2026-12-25), 큰 파일 TOP 5
- [ ] **문서 최신화** — `README.md` · `docs/PRODUCT.md` · `DESIGN.md` · `docs/SECURITY.md` 의 숫자와 명령이 코드와 맞나 (`python3 scripts/verify_doc_sync.py --gate` → 3/3)
- [ ] **의존성 · 보안** — `npm outdated`(메이저 1개 이상 뒤) · `python3 tests/test_security.py`(8/8) · `python3 scripts/gate_selftest.py`(4/4) · 비밀 키 섞임(`repo_standard.py lint` RS-10)
- [ ] **남겨 둔 표시** — `src/` · `docs/index.html` · `scripts/` 의 TODO · FIXME · 임시 주석 개수와 늘어난 것
- [ ] **크래시 · 오류 로그** — `tests/func_test.py` 의 콘솔 오류 0건 확인, 1920/390 가로 넘침 0px 확인
- [ ] **문서–레시피 정합** — `.claude/skills/verify/verify.recipe.json` 의 `ready_ms` 한도와 실측(`verify-report.json`)이 맞나, 실패한 확인이 없는가

## 보고 형식

| 항목 | 지난주 | 이번 주 | 조치(했나 / 사람이 정할 것) |
|---|---|---|---|
| 예: 기능 회귀 | 23 / 23 | 23 / 23 | 유지 |
| 예: CI 소요 | 55초 | 58초 | 유지 |
