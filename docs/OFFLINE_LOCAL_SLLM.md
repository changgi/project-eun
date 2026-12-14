# 폐쇄망·망분리에서 쓰기 — 원본 미전송 · 로컬 sLLM

project-eun의 쇼케이스(`docs/index.html`)는 **정적 페이지 한 장**입니다. 서버도, 데이터베이스도, 분석 스크립트도 없습니다.
그래서 폐쇄망 반입이 가장 단순한 축에 듭니다 — 폴더를 복사해 내부 웹서버에 올리면 그대로 돕니다.

---

## 1. 원본은 나가지 않는다

- **백엔드가 없습니다.** 검색·필터·인용·문서 생성이 모두 브라우저 안에서 끝나고, 생성 중 외부 전송은 0건입니다.
- **분석 도구를 넣지 않았습니다.** Google Analytics·광고·추적 픽셀이 없습니다.
- **폰트도 자체 호스팅입니다.** 2026-12-14에 jsDelivr·Google Fonts 두 곳을 걷어내고 `docs/fonts/`로 바꿨습니다(라이선스 전문 `docs/fonts/OFL.txt`).
  - `pretendard-var.woff2` — 본문 (SIL OFL 1.1)
  - `noto-serif-kr-var.woff2` — 제목, 가변 굵기 100–900 (SIL OFL 1.1)
  - 이제 페이지가 외부에 요청하는 것은 **없습니다**(링크를 눌러 이동할 때 제외).
- 사이트 내용은 공개 자료에서 옮긴 것이고, 공개되지 않은 항목은 비워 두었습니다(추정으로 채우지 않음).

## 2. 반입 절차 (3단계)

```bash
# 1) 반입 승인용 묶음 만들기 (인터넷 되는 준비 PC)
git clone https://github.com/changgi/project-eun.git && cd project-eun
tar -czf project-eun-showcase.tgz docs/            # docs만 있으면 화면은 완전히 돕니다
sha256sum project-eun-showcase.tgz > project-eun-showcase.tgz.sha256

# 2) 보안성 심사 — 해시·파일 목록·외부 도메인 0건 확인
grep -o 'https\?://[^"'"'"' ]*' docs/index.html | sort -u   # 링크만 남고 자산 URL은 없어야 함

# 3) 내부 웹서버에 올리기 (예: nginx)
sudo mkdir -p /var/www/eun && sudo tar -xzf project-eun-showcase.tgz -C /var/www/eun --strip-components=1
#   http://<내부주소>/ → 그대로 동작. 외부 인터넷 없이 검색·필터·.doc·.zip 모두 사용 가능
```

- Next.js 원본 앱(`src/`)을 돌리려면 Node 20 이상이 필요합니다. 화면 시연만 필요하면 `docs/`만으로 충분합니다.
- `docs/` 안의 링크 중 GitHub·Vercel 주소는 **눌렀을 때만** 나가는 링크이고, 페이지 로드에는 쓰이지 않습니다. 폐쇄망에서는 그 링크를 내부 주소로 바꾸거나 지우십시오.

## 3. 초안·요약이 필요할 때 — 모델은 이 PC 안에

연혁 문장을 다듬거나 요약 초안을 만들 때만 모델이 필요합니다. 이때도 원문이 나가지 않도록 **루프백**에만 붙입니다.

```bash
# Ollama (가장 간단)
ollama pull exaone3.5:7.8b        # 준비 PC에서 받아 ~/.ollama/models 를 복사 반입
ollama serve                      # 127.0.0.1:11434 로만 열린다

# vLLM (GPU가 있을 때)
python -m vllm.entrypoints.openai.api_server \
  --model ./models/EXAONE-3.5-8B-Instruct --host 127.0.0.1 --port 8000
```

| 모델 | 크기 | 이 작업에서의 강점 | 주의 |
|---|---|---|---|
| **EXAONE 3.5** | 2.4B / 7.8B | 한국어 행정 문체, 연혁 서술 다듬기 | 상업 이용 별도 협의 |
| **Gemma 3** | 4B / 12B | 4B는 CPU에서도 동작 | Gemma 라이선스 확인 |
| **HyperCLOVA X SEED** | 3B / 8B | 한국어 특화 | 사용 약관·반입 심사 |
| **Qwen2.5** | 3B / 7B | 요약·정리 안정 | 한국어 행정 용어는 EXAONE보다 약함 |

## 4. 사람이 판단한다

- **연혁·날짜·직함은 생성하지 않습니다.** `src/data/content.ts`의 값이 화면에 그대로 나가고, 모델은 문장 다듬기에만 씁니다.
- 공개 자료에 없는 항목은 **비워 둡니다**(예: 제6대 이사장 재임 기간, 2019~2024년 연혁). 모델에게 물어 채우지 마십시오.
- 생성한 초안은 `temperature 0~0.2`로 두고, 사람이 원문과 대조한 뒤에만 반영합니다.

## 5. 장애 대응

| 증상 | 확인 | 조치 |
|---|---|---|
| 제목이 명조로 안 보임 | `docs/fonts/noto-serif-kr-var.woff2` 존재 | 폰트 파일 누락 — `docs/fonts/`째로 복사 |
| 글자가 네모(□)로 보임 | 폰트 파일이 가변본인지 | 가변본(`*-var.woff2`)을 쓰면 새 문구도 그대로 나온다 — 서브셋으로 바꿨다면 그때 다시 만들어야 한다 |
| 검색이 0건 | 검색 대상은 연혁 24건 | 시설명·인물명은 검색 밖 — 데이터를 늘리려면 `content.ts`에 항목 추가 |
| .doc이 안 열림 | 다운로드 차단 정책 | 브라우저 다운로드 허용, 또는 내부 결재 시스템에 붙여 열기 |
| EN에서 한글이 섞임 | 자료 값(기관명·연혁) | 설계상 원문 표기 유지 — 번역 대상이 아님 |
