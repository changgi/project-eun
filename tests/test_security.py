#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""project-eun 보안 회귀 시험 — 쇼케이스(docs/index.html) · Next.js 앱(src/)의 정적 불변식.

왜 있나
  쇼케이스는 연혁·인사 데이터를 innerHTML 로 그리고, ?q= 로 들어온 검색어를 이웃 도구 링크로
  넘긴다. 그 경계(HTML 이스케이프 · URL 인코딩 · 입력 정리 · 새 창 링크 noopener)가 풀리면
  XSS·매개변수 주입·역탭내빙으로 이어진다. 기존 tests/func_test.py(Playwright, 23/23)는 기능
  회귀를 보지만 CI 러너에는 브라우저가 없다. 이 시험은 표준 라이브러리만으로 그 보안 불변식을
  지킨다(CI 에서 그대로 실행). 옆의 scripts/gate_selftest.py 가 일부러 결함을 넣어 이 시험이
  실제로 빨강이 되는지 확인한다.

실행: python3 tests/test_security.py
"""
from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "index.html"


class ShowcaseSecurity(unittest.TestCase):
    """docs/index.html — 정적 쇼케이스(브라우저에서 바로 여는 한 장)."""

    def setUp(self):
        self.html = DOC.read_text(encoding="utf-8")

    def test_esc_escapes_html_metacharacters(self):
        # 연혁·인사 데이터를 innerHTML 로 붙일 때 쓰는 esc() — & < > " 를 모두 치환해야 한다.
        m = re.search(r"^.*function esc\(s\).*$", self.html, re.M)
        self.assertIsNotNone(m, "esc() 정의를 찾지 못했다")
        line = m.group(0)
        self.assertIn(r'replace(/[&<>"]/g', line, "esc() 가 HTML 메타문자를 치환하지 않는다")
        for entity in ("&amp;", "&lt;", "&gt;", "&quot;"):
            self.assertIn(entity, line, f"esc() 에 {entity} 치환이 없다")

    def test_handoff_href_encodes_query(self):
        # ?q= 연계 링크(xhHref)는 검색어를 encodeURIComponent 로 붙여야 한다.
        self.assertRegex(
            self.html,
            re.escape('"q=" + encodeURIComponent(q)'),
            "연계 링크의 q 값이 encodeURIComponent 로 인코딩되지 않는다",
        )

    def test_query_param_strips_control_chars_and_caps_120(self):
        # ?q= 로 들어온 검색어는 제어문자를 지우고 120자로 자른다.
        m = re.search(r"var inQ = \(new URLSearchParams\(location\.search\)\.get\(\"q\"\).*?;", self.html, re.S)
        self.assertIsNotNone(m, "?q= 처리 블록을 찾지 못했다")
        block = m.group(0)
        self.assertIn(r"\u0000-\u001f", block, "?q= 검색어에서 제어문자를 지우지 않는다")
        self.assertIn(".slice(0, 120)", block, "?q= 검색어를 120자로 자르지 않는다")

    def test_handoff_query_shown_with_textcontent(self):
        # 넘어온 검색어는 화면에 textContent 로만 쓴다(innerHTML 금지).
        self.assertIn("xhQ.textContent", self.html, "연계 검색어를 textContent 로 표시하지 않는다")
        self.assertNotIn("xhQ.innerHTML", self.html, "연계 검색어를 innerHTML 로 넣고 있다")

    def test_handoff_links_set_href_through_helper(self):
        # 세 이웃 도구 링크는 헬퍼(xhHref)로 href 를 만든다 — 직접 문자열을 붙이지 않는다.
        self.assertIn('a.setAttribute("href", xhHref(', self.html, "연계 링크가 xhHref 헬퍼를 거치지 않는다")
        self.assertIn('setAttribute("href"', self.html)

    def test_blank_links_have_rel_noopener(self):
        # 새 창으로 여는 모든 링크에 rel="noopener" (역탭내빙 방지).
        anchors = re.findall(r"<a\b[^>]*>", self.html)
        blank = [a for a in anchors if 'target="_blank"' in a]
        self.assertTrue(blank, "target=_blank 링크가 하나도 없다 — 시험이 헛돈다")
        missing = [a[:120] for a in blank if 'rel="noopener"' not in a]
        self.assertEqual(missing, [], f"rel=noopener 없는 새 창 링크 {len(missing)}개")

    def test_no_dangerous_dom_apis(self):
        # eval · new Function · document.write 금지.
        for pat in (r"\beval\s*\(", r"\bnew\s+Function\s*\(", r"\bdocument\.write\s*\("):
            self.assertNotRegex(self.html, pat, f"위험한 DOM API 가 남아 있다: {pat}")


class NextAppSecurity(unittest.TestCase):
    """src/ — Next.js 앱(공개 소스)."""

    def test_no_dangerously_set_inner_html(self):
        hits = []
        for p in sorted((ROOT / "src").rglob("*.tsx")) + sorted((ROOT / "src").rglob("*.ts")):
            if "dangerouslySetInnerHTML" in p.read_text(encoding="utf-8", errors="replace"):
                hits.append(p.relative_to(ROOT).as_posix())
        self.assertEqual(hits, [], f"dangerouslySetInnerHTML 사용: {hits}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
