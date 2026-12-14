#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""project-eun — 쇼케이스 상호작용 실측 (재현 가능)

docs/index.html 을 실제 Chromium 으로 열어, 담당자가 실제로 하는 동작(검색·필터·
보고서 내려받기)의 시간을 잰다. 결과는 docs/BENCHMARK.md · README · docs/index.html 의
'실측' 표로 그대로 옮긴다.

    python3 bench/interaction_bench.py                  # 로컬 docs/index.html
    python3 bench/interaction_bench.py https://project-eun.archives.ai.kr/

측정
  · 검색 응답 — 키워드를 넣고 결과 건수가 바뀌는 순간까지 (5회, 중앙값)
  · 필터 반응 — 단계 칩을 눌러 건수가 바뀌는 순간까지 (3회)
  · A4 1장 브리핑(.doc) 생성 — 내려받기 완료까지 (3회)
  · 첫 화면 로드 — load 이벤트까지 (3회)

한계
  · 이 컨테이너의 headless Chromium 1개, 같은 조건에서만 비교 가능한 상대값이다.
  · 담당자 PC·기관망 조건(백신·프록시·저사양)에서는 더 느릴 수 있다.
  · 'Before'의 수작업 시간은 측정값이 아니라 추정이며 표에서 구분해 적는다.
"""

from __future__ import annotations

import json
import os
import statistics
import sys
import time
from pathlib import Path

os.environ["LD_LIBRARY_PATH"] = os.environ.get("DESIGN17_PW_LIBS", "/workspace/pwlibs") + ":" + os.environ.get("LD_LIBRARY_PATH", "")
from playwright.sync_api import sync_playwright  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
TARGET = sys.argv[1] if len(sys.argv) > 1 else "file://" + str(REPO / "docs" / "index.html")
OUT = REPO / "bench" / "results" / "interaction.json"

KEYWORDS = ["주차", "수영", "인증", "이사장", "체육"]
STEPS = ["2단계", "3단계", "4단계"]


def wait_count_change(page, before: str, timeout: int = 3000) -> float:
    t0 = time.perf_counter()
    page.wait_for_function(
        "prev => { const el = document.getElementById('tlCount'); return el && el.textContent.trim() !== prev; }",
        arg=before, timeout=timeout)
    return (time.perf_counter() - t0) * 1000


def main() -> int:
    rows: dict[str, list[float]] = {"search_ms": [], "filter_ms": [], "export_ms": [], "load_ms": []}
    details = []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True)
        page = ctx.new_page()

        for _ in range(3):
            t0 = time.perf_counter()
            page.goto(TARGET, wait_until="load")
            rows["load_ms"].append((time.perf_counter() - t0) * 1000)
            page.wait_for_timeout(600)

        page.locator("#tlQuery").scroll_into_view_if_needed()
        for kw in KEYWORDS:
            before = page.locator("#tlCount").inner_text().strip()
            page.fill("#tlQuery", kw)
            ms = wait_count_change(page, before)
            rows["search_ms"].append(ms)
            details.append({"keyword": kw, "count": page.locator("#tlCount").inner_text().strip(),
                            "ms": round(ms, 1)})
            page.fill("#tlQuery", "")
            page.wait_for_timeout(150)

        # 단계 필터 — 칩 목록에서 눌러 건수 변화까지
        chips = page.locator("[data-phase], .tl-step-chip, .chip")
        for label in STEPS:
            try:
                chip = page.get_by_role("button", name=label).first
                if chip.count() == 0:
                    continue
                before = page.locator("#tlCount").inner_text().strip()
                chip.click()
                rows["filter_ms"].append(wait_count_change(page, before))
            except Exception as e:  # 칩 이름이 사이트 언어와 다르면 건너뛴다
                details.append({"filter_skipped": label, "why": str(e)[:80]})

        # A4 1장 브리핑(.doc) 생성
        for _ in range(3):
            try:
                btn = page.get_by_role("button", name=lambda n: "A4" in str(n)).first
            except Exception:
                btn = None
            try:
                target = btn if btn and btn.count() else page.locator("button:has-text('브리핑')").first
                with page.expect_download(timeout=15000) as dl:
                    t0 = time.perf_counter()
                    target.click()
                path = dl.value
                rows["export_ms"].append((time.perf_counter() - t0) * 1000)
                details.append({"export": path.suggested_filename})
            except Exception as e:
                details.append({"export_error": str(e)[:120]})
                break

        browser.close()

    def stat(xs: list[float]) -> dict:
        if not xs:
            return {"n": 0}
        return {"n": len(xs), "median_ms": round(statistics.median(xs), 1),
                "min_ms": round(min(xs), 1), "max_ms": round(max(xs), 1)}

    rep = {
        "target": TARGET,
        "viewport": "1440×900 · headless Chromium",
        "metrics": {k: stat(v) for k, v in rows.items()},
        "details": details,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    for k, v in rep["metrics"].items():
        print(k, v)
    print("details:")
    for d in details[:12]:
        print(" ", d)
    print("JSON →", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
