#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""project-eun 쇼케이스 회귀 테스트 (KO/EN · 내보내기 · 연구 브리핑).

사용:
  python tests/func_test.py                      # file:// 로컬 docs/index.html
  python tests/func_test.py https://project-eun.archives.ai.kr/

검사 항목
  1  KO/EN 전환 — 제목·설명·내비·푸터, EN 화면에 한글 텍스트 0
  2  키워드 칩 30개 — EN 라벨 전환(+더 보기로 전체 공개), 한글 라벨 0
  3  연대 슬라이더 요약 바 — EN 라벨
  4  연대 비교표 9열 · 비교표 CSV 15열 — EN 헤더·값
  5  연혁 CSV · 연혁 조사 보고서(.doc) — 현재 언어로 생성
  6  인용 모달 — KCI · BibTeX · RIS 3형식 EN
  7  연구 요약 패키지(.zip) — 7파일 · EN 파일명·내용
  8  A4 1장 연구 브리핑(.doc) — UTF-8 BOM · HTML-doc · 1쪽 · 조건 반영
  9  회귀 — 단계/검색/분포/비교/축/내보내기
 10  콘솔 오류 0 · 1920/390 가로 넘침 0 (KO·EN)
"""
import io
import os
import re
import sys
import zipfile

os.environ["LD_LIBRARY_PATH"] = os.environ.get("DESIGN17_PW_LIBS", "/workspace/pwlibs") + ":" + os.environ.get("LD_LIBRARY_PATH", "")
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = sys.argv[1] if len(sys.argv) > 1 else "file://" + os.path.join(REPO, "docs", "index.html")
if not TARGET.startswith("http") and not TARGET.startswith("file:"):
    TARGET = "file://" + os.path.abspath(TARGET)
BASE = TARGET.split("?")[0]

results = []


def log(name, ok, extra=""):
    results.append((name, bool(ok), extra))
    print(("PASS " if ok else "FAIL ") + name + (" | " + str(extra) if extra else ""))


def dl_bytes(page, selector, timeout=15000):
    with page.expect_download(timeout=timeout) as d:
        page.click(selector)
    dl = d.value
    path = dl.path()
    return dl.suggested_filename, open(path, "rb").read()


def korean_visible(page):
    return page.evaluate(
        """() => {
      const out=[];
      const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n;
      while(n=w.nextNode()){
        const t=(n.nodeValue||'').trim();
        if(!t || !/[\\uAC00-\\uD7A3]/.test(t)) continue;
        const el=n.parentElement;
        if(!el) continue;
        const st=getComputedStyle(el);
        if(st.display==='none'||st.visibility==='hidden') continue;
        if(el.closest('script,style')) continue;
        out.push(t.slice(0,80));
      }
      return out;
    }"""
    )


def pdf_pages(page, html):
    page.set_content(html)
    page.emulate_media(media="print")
    pdf = page.pdf(format="A4", print_background=True, prefer_css_page_size=True)
    return pdf.count(b"/Type /Page") - pdf.count(b"/Type /Pages")


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True, locale="ko-KR")
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(1200)

    # 1. KO → EN
    ko_h1 = page.inner_text("h1")
    page.click('button[data-setlang="en"]')
    page.wait_for_timeout(700)
    en_h1 = page.inner_text("h1")
    lang_attr = page.get_attribute("html", "lang")
    remains = korean_visible(page)
    alt_ko = page.eval_on_selector_all("img[alt]", "els=>els.filter(e=>/[가-힣]/.test(e.alt)).map(e=>e.alt)")
    log("KO/EN 전환 · html lang · EN 제목", en_h1 != ko_h1 and lang_attr == "en" and "Eunpyeong" in en_h1, f"{lang_attr} / {en_h1[:30]}")
    log("EN 화면 한글 텍스트 0 · 이미지 alt", len(remains) == 0 and len(alt_ko) == 0, f"text={remains[:3]} alt={alt_ko[:3]}")

    # 2. 키워드 칩 30
    badge = page.inner_text("#kwTotal")
    total = page.evaluate("() => document.querySelectorAll('.kw-chip').length")
    for _ in range(4):
        more = page.query_selector_all('.kw-more[aria-expanded="false"]')
        if not more:
            break
        more[0].click()
        page.wait_for_timeout(250)
    page.wait_for_timeout(300)
    all_chips = page.evaluate("() => Array.from(document.querySelectorAll('.kw-chip')).map(e=>e.textContent.trim())")
    ko_chips = [c for c in all_chips if re.search("[가-힣]", c)]
    log("키워드 칩 30개 · EN 라벨", "30" in badge and total == 18 and len(all_chips) == 30 and not ko_chips, f"badge={badge} first={total} all={len(all_chips)} ko={ko_chips[:2]}")

    # 3. 연대 슬라이더 요약 바
    span_txt = page.inner_text("#spSum").lower()
    log("연대 슬라이더 요약 바 EN", "period" in span_txt and "records" in span_txt and not re.search("[가-힣]", span_txt), span_txt.replace("\n", " ")[:80])

    # 4. 비교표 9열 · CSV 15열
    heads = page.eval_on_selector_all("#tbTable thead th", "els=>els.map(e=>e.textContent.trim())")
    name4, raw4 = dl_bytes(page, "#tbCsv")
    txt4 = raw4.decode("utf-8-sig")
    hdr4 = txt4.splitlines()[0].split(",")
    log("연대 비교표 9열 EN", len(heads) == 9 and heads[0] == "Era" and heads[-1] == "Leading topic", " | ".join(heads))
    log("비교표 CSV 15열 EN · UTF-8 BOM", raw4[:3] == b"\xef\xbb\xbf" and len(hdr4) == 15 and hdr4[0] == "Era" and hdr4[-1] == "Award · evaluation", f"{name4} · {len(hdr4)}열")

    # 5. 연혁 CSV · 연혁 조사 보고서
    name5, raw5 = dl_bytes(page, "#tlCsv")
    txt5 = raw5.decode("utf-8-sig")
    hdr5 = txt5.splitlines()[0].split(",")
    name5b, raw5b = dl_bytes(page, "#tlDoc")
    doc5 = raw5b.decode("utf-8-sig")
    log("연혁 CSV EN · BOM", raw5[:3] == b"\xef\xbb\xbf" and hdr5[:3] == ["No.", "Record no.", "Phase"] and "Ordinance" in txt5, f"{name5} · {len(hdr5)}열")
    log("연혁 조사 보고서(.doc) EN · BOM", raw5b[:3] == b"\xef\xbb\xbf" and 'lang="en"' in doc5 and "Twenty-year timeline research report" in doc5 and "어" not in re.sub("<[^>]+>", "", doc5.split("<body", 1)[-1])[:20000], name5b)

    # 6. 인용 모달
    page.click("#events li:nth-child(1) .cite-btn")
    page.wait_for_timeout(400)
    fmts = page.inner_text("#cdFmts")
    log("인용 모달 KCI·BibTeX·RIS EN", "Korean Citation Index" in fmts and "@misc{eun" in fmts and "TY  - GEN" in fmts and "EUN-REC" in fmts, fmts.replace("\n", " ")[:90])
    page.click("#cdClose")
    page.wait_for_timeout(200)

    # 7. 연구 패키지 7파일
    name7, raw7 = dl_bytes(page, "#tlPkg")
    zf = zipfile.ZipFile(io.BytesIO(raw7))
    files7 = zf.namelist()
    readme7 = zf.read("00-README.txt").decode("utf-8")
    csv7 = zf.read("01-records.csv").decode("utf-8-sig")
    cmp7 = zf.read("02-era-comparison.csv").decode("utf-8-sig")
    log("연구 패키지 7파일 · EN 파일명", name7.startswith("eunpyeong-research-pack") and len(files7) == 7 and "01-records.csv" in files7, f"{name7} · {files7}")
    log("패키지 내부 EN (안내·CSV 2종)", "research pack" in readme7 and csv7.startswith("No.,Record no.") and cmp7.startswith("Era,Period") and len(cmp7.splitlines()[0].split(",")) == 15, readme7.splitlines()[0][:50])

    # 8. A4 1장 연구 브리핑
    name8, raw8 = dl_bytes(page, "#tlBrief")
    brief8 = raw8.decode("utf-8-sig")
    pages8 = pdf_pages(page, brief8)
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(900)
    page.click('button[data-setlang="en"]')
    page.wait_for_timeout(500)
    # 조건 필터 후 브리핑 수록 건수 반영
    page.click("#phases button.phase:nth-of-type(3)")
    page.wait_for_timeout(400)
    filtered_n = page.evaluate("() => document.querySelectorAll('#events li').length")
    name8b, raw8b = dl_bytes(page, "#tlBrief")
    brief8b = raw8b.decode("utf-8-sig")
    pages8b = pdf_pages(page, brief8b)
    ok8 = (raw8[:3] == b"\xef\xbb\xbf" and 'lang="en"' in brief8 and "mso-application" not in brief8
           and "EUN-BRF-" in brief8 and "A4" not in brief8 and pages8 == 1)
    ok8b = (pages8b == 1 and ("%d of" % filtered_n) in brief8b or ("%d of 24" % filtered_n) in brief8b)
    log("A4 1장 연구 브리핑(.doc) EN · BOM · 1쪽", ok8 and ok8b, f"{name8} pages={pages8} / filtered={filtered_n} pages={pages8b} file={name8b}")

    # KO 브리핑도 1쪽
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(800)
    page.click('button[data-setlang="ko"]')
    page.wait_for_timeout(500)
    name8c, raw8c = dl_bytes(page, "#tlBrief")
    brief8c = raw8c.decode("utf-8-sig")
    pages8c = pdf_pages(page, brief8c)
    log("A4 1장 연구 브리핑(.doc) KO · 1쪽 · 5개 절", pages8c == 1 and all(k in brief8c for k in ["1. 연대별 분포", "2. 주요 이정표", "3. 한 줄 해석", "4. 인용·출처", "5. 확인 사항"]), f"{name8c} pages={pages8c}")

    # 9. 회귀 (KO)
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(900)
    c0 = page.inner_text("#tlCount")
    page.click("#phases button.phase:nth-of-type(3)")
    page.wait_for_timeout(400)
    c1 = page.inner_text("#tlCount")
    n1 = page.eval_on_selector_all("#events li", "els=>els.length")
    page.click("#phases button.phase:nth-of-type(1)")
    page.wait_for_timeout(400)
    n2 = page.eval_on_selector_all("#events li", "els=>els.length")
    log("단계 필터", c0 != c1 and n1 < 24 and n2 == 24, f"{c0} -> {c1} ({n1}) -> ({n2})")

    page.fill("#tlQuery", "인증")
    page.wait_for_timeout(400)
    ns = page.eval_on_selector_all("#events li", "els=>els.length")
    page.click("#tlClear")
    page.wait_for_timeout(300)
    nclr = page.eval_on_selector_all("#events li", "els=>els.length")
    log("검색 · 지우기", 0 < ns < 24 and nclr == 24, f"{ns}건 · clear={nclr}")

    page.click("#tdBar button.td-seg:nth-child(3)")
    page.wait_for_timeout(300)
    on = page.eval_on_selector_all("#tdBar button.td-seg.on", "els=>els.length")
    nd = page.eval_on_selector_all("#events li", "els=>els.length")
    page.click("#tdBar button.td-seg:nth-child(3)")
    page.wait_for_timeout(300)
    nd2 = page.eval_on_selector_all("#events li", "els=>els.length")
    log("연대 분포 바 클릭", on == 1 and nd < 24 and nd2 == 24, f"on={on} {nd} → {nd2}")

    page.click("#events li:nth-child(1) .cmp-btn")
    page.wait_for_timeout(200)
    page.click("#events li:nth-child(5) .cmp-btn")
    page.wait_for_timeout(300)
    status = page.inner_text("#cmpStatus")
    rows = page.eval_on_selector_all("#cmpGrid .cg-row", "e=>e.length")
    page.click("#cmpPresets button:nth-of-type(2)")
    page.wait_for_timeout(300)
    st2 = page.inner_text("#cmpStatus")
    page.click("#cmpSwap")
    page.wait_for_timeout(300)
    st3 = page.inner_text("#cmpStatus")
    log("두 시기 비교 · 프리셋 · A↔B", "A" in status and "B" in status and rows > 3 and st2 != status and st3 != st2, f"rows={rows}")

    page.click("#axis .tick:nth-of-type(8)")
    page.wait_for_timeout(300)
    foc = page.eval_on_selector_all("#axis .tick.focus", "e=>e.length")
    log("축 점 클릭 → 연혁 강조", foc == 1, f"focus={foc}")

    for sel, nm in [("#tlSum", "종합 요약서"), ("#tlOnb", "발표 대본"), ("#orgDoc", "전체 조사 보고서")]:
        try:
            fn, raw = dl_bytes(page, sel)
            head = raw[:3]
            log(f".doc 내보내기 — {nm}", len(raw) > 3000 and head == b"\xef\xbb\xbf", f"{fn} {len(raw)}B")
        except Exception as e:
            log(f".doc 내보내기 — {nm}", False, str(e)[:100])

    # 10. 콘솔 오류 · 넘침 (KO·EN × 1920·390)
    overflows = []
    errs_all = []
    for w, h, label in [(1920, 1080, "1920"), (390, 844, "390")]:
        for q in ["", "?lang=en"]:
            c2 = browser.new_context(viewport={"width": w, "height": h}, locale="ko-KR")
            pg2 = c2.new_page()
            pg2.on("console", lambda m: errs_all.append(m.text) if m.type == "error" else None)
            pg2.on("pageerror", lambda e: errs_all.append(str(e)))
            pg2.goto(BASE + q, wait_until="load")
            pg2.wait_for_timeout(1100)
            sw = pg2.evaluate("() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth)")
            iw = pg2.evaluate("() => window.innerWidth")
            overflows.append((label + (" EN" if q else " KO"), max(0, sw - iw)))
            c2.close()
    log("가로 넘침 0px (1920·390 × KO·EN)", all(v == 0 for _, v in overflows), overflows)
    log("콘솔 오류 0", len(errs_all) == 0, errs_all[:3])

    browser.close()

passed = sum(1 for r in results if r[1])
print(f"\n== {passed} / {len(results)} passed")
sys.exit(0 if passed == len(results) else 1)
