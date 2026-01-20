# Instagram Book Carousel Generator

화제의 유명인이 추천한 책을 인스타그램 캐러셀 이미지로 자동 생성하는 워크플로우입니다.

## 워크플로우 개요

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  celebrity-  │───▶│  book-       │───▶│  korean-     │───▶│  book-info-  │───▶│  instagram-  │
│  finder      │    │  finder      │    │  checker     │    │  collector   │    │  designer    │
└──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
     │                    │                    │                    │                    │
     ▼                    ▼                    ▼                    ▼                    ▼
 이번 주 화제      유명인 추천 책       한국어 번역본        알라딘 API로        이미지 6장
 유명인 검색       7-10권 검색         존재 확인           책 정보 수집         생성
```

## 에이전트 설명

### 1. celebrity-finder
이번 주 긍정적으로 화제가 된 유명인사를 검색합니다.
- 수상, 성과, 기부 등 긍정적 이슈 중심
- Output: `output/celebrity.json`

### 2. book-finder
유명인사가 추천하거나 영감을 받은 책을 검색합니다.
- 인터뷰, 기사, SNS 등에서 언급된 책
- 이전에 사용한 책은 제외 (중복 방지)
- Output: `output/recommended_books.json`

### 3. korean-checker
검색된 책의 한국어 번역본 존재 여부를 확인합니다.
- 알라딘, 교보문고 등에서 번역본 검색
- Output: `output/korean_books.json`

### 4. book-info-collector
알라딘 API를 사용하여 책의 상세 정보를 수집합니다.
- 제목, 저자, 출판사, ISBN
- 표지 이미지 (cover500 고해상도)
- 책 설명 기반 한줄 요약 생성
- **표지 이미지가 없는 책은 제외**
- Output: `output/book_info.json`, `output/covers/`

### 5. instagram-designer
인스타그램 캐러셀 이미지 6장을 생성합니다.

| 이미지 | 내용 | 생성 방식 |
|--------|------|-----------|
| 1번 | 표지 (유명인 + 타이틀) | **nanobanana** (Gemini API) |
| 2번 | 책 #1 소개 | **frontend-design** (HTML/CSS) |
| 3번 | 책 #2 소개 | **frontend-design** (HTML/CSS) |
| 4번 | 책 #3 소개 | **frontend-design** (HTML/CSS) |
| 5번 | 책 #4 소개 | **frontend-design** (HTML/CSS) |
| 6번 | 책 #5 소개 | **frontend-design** (HTML/CSS) |

Output: `output/instagram_posts/`

---

## Instagram Designer 상세

### nanobanana (Gemini API) - 1번 이미지

**역할:** 표지 이미지 생성

```bash
python .claude/skills/nanobanana/scripts/generate_image.py cover \
  --celebrity "유명인 이름" \
  --title "유명인이 추천하는 책 5권" \
  --theme midnight_gold \
  --output output/instagram_posts/instagram_01_cover.png
```

**특징:**
- AI가 유명인 초상화 + 배경 + 타이틀을 생성
- 프롬프트 기반으로 이미지를 "상상"해서 그림
- 창의적 요소 담당 (유명인 얼굴, 배경 디자인)

### frontend-design (HTML/CSS + Playwright) - 2~6번 이미지

**역할:** 책 소개 이미지 생성 (실제 알라딘 표지 사용)

```bash
python .claude/skills/frontend-design/scripts/generate_book_slide.py \
  --number 1 \
  --title "책 제목" \
  --author "저자명" \
  --summary "한줄 요약" \
  --cover-url "https://image.aladin.co.kr/.../cover500/..." \
  --theme midnight_gold \
  --output output/instagram_posts/instagram_02_book1.png
```

**특징:**
- **실제 알라딘 표지 이미지 사용** (`<img src="알라딘URL">`)
- HTML/CSS 템플릿 → Playwright 스크린샷 → PNG
- 픽셀 단위 정밀 제어
- 매번 동일한 결과 보장
- 고해상도 표지 (cover500)

### 왜 이렇게 분리했는가?

| 문제 | 해결책 |
|------|--------|
| Gemini가 책 표지를 "상상"해서 그림 | frontend-design으로 실제 알라딘 표지 삽입 |
| 유명인 초상화는 AI가 생성해야 함 | nanobanana(Gemini)가 표지 담당 |
| 책 이미지 디자인 일관성 필요 | HTML/CSS 템플릿으로 동일한 레이아웃 보장 |

---

## 디자인 사양

```
┌─────────────────────────────────────┐
│         1080 x 1350px (4:5)         │
│  ┌─────────────────────────────┐    │
│  │      padding: 30px          │    │
│  │  ┌───────────┬───────────┐  │    │
│  │  │           │           │  │    │
│  │  │   책      │    01     │  │    │
│  │  │   표지    │           │  │    │
│  │  │   420x    │  책 제목  │  │    │
│  │  │   630px   │  저자     │  │    │
│  │  │           │  요약     │  │    │
│  │  │   42%     │   58%     │  │    │
│  │  └───────────┴───────────┘  │    │
│  └─────────────────────────────┘    │
└─────────────────────────────────────┘
```

### 테마: midnight_gold

| 요소 | 색상 | 크기 |
|------|------|------|
| 배경 | #0a0a0a → #1a1a2e | - |
| 번호 | #FFD700 | 140px |
| 제목 | #FFFFFF | 64px |
| 저자 | #9CA3AF | 40px |
| 요약 | #E5E7EB | 40px |

---

## 설치

### 1. 의존성 설치

```bash
pip install -r requirements.txt
pip install playwright
playwright install chromium
```

### 2. API 키 설정

`config/secrets.json` 파일 생성:

```json
{
  "GEMINI_API_KEY": "your-gemini-api-key",
  "ALADIN_TTB_KEY": "your-aladin-ttb-key"
}
```

---

## 사용법

### Claude Code에서 실행

```
도서 인스타그램 포스트 시작
```

또는 각 단계별로 실행:

```
1. celebrity-finder 에이전트 실행
2. book-finder 에이전트 실행
3. korean-checker 에이전트 실행
4. book-info-collector 에이전트 실행
5. instagram-designer 에이전트 실행
```

### 직접 실행

```bash
python agents/instagram-designer.py
```

---

## 디렉토리 구조

```
agent_test/
├── .claude/
│   ├── agents/                    # 에이전트 정의
│   │   ├── celebrity-finder.md
│   │   ├── book-finder.md
│   │   ├── korean-checker.md
│   │   ├── book-info-collector.md
│   │   └── instagram-designer.md
│   └── skills/                    # 스킬 정의
│       ├── nanobanana/            # Gemini 이미지 생성
│       │   ├── SKILL.md
│       │   └── scripts/generate_image.py
│       ├── frontend-design/       # HTML/CSS 이미지 생성
│       │   ├── SKILL.md
│       │   ├── scripts/generate_book_slide.py
│       │   └── templates/book_slide.html
│       └── aladin-api/            # 알라딘 API
│           └── SKILL.md
├── agents/                        # Python 에이전트 스크립트
├── scripts/                       # 유틸리티 스크립트
│   ├── aladin_search.py
│   ├── download_image.py
│   └── history_manager.py
├── config/
│   └── secrets.json               # API 키 (gitignore)
├── data/
│   └── post_history.json          # 포스트 이력 (중복 방지)
└── output/
    ├── instagram_posts/           # 생성된 이미지
    └── covers/                    # 다운로드된 표지
```

---

## 이력 관리

`data/post_history.json`에 생성된 포스트 이력이 저장됩니다.

- 동일한 유명인이 선택되면 이전에 사용한 책은 제외
- 중복 콘텐츠 방지

```json
{
  "posts": [
    {
      "id": 1,
      "celebrity": "폴 토마스 앤더슨",
      "created_at": "2026-01-18T23:00:33",
      "books": [...],
      "theme": "midnight_gold",
      "image_count": 6
    }
  ]
}
```

---

## 라이선스

MIT License
