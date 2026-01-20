# Frontend Design Skill

HTML/CSS 템플릿을 사용하여 인스타그램 이미지를 생성합니다. Playwright로 렌더링하여 PNG로 변환합니다.

## 주요 기능

- **책 소개 슬라이드 생성**: 실제 알라딘 표지 이미지를 사용한 인스타그램 이미지
- **정확한 디자인**: nanobanana 이미지를 분석하여 동일한 디자인 재현
- **테마 지원**: midnight_gold, deep_ocean, royal_purple, forest_night

## 사전 요구사항

```bash
# Playwright 설치
pip install playwright
playwright install chromium
```

## 디자인 사양

| 항목 | 값 |
|------|-----|
| 전체 크기 | 1080 x 1350px (4:5) |
| Safe Area | 상하 135px |
| 좌우 여백 | 60px |
| 폰트 | Pretendard |

### 색상 (midnight_gold 테마)

| 요소 | 색상 |
|------|------|
| 배경 | #0a0a0a → #1a1a2e (그라디언트) |
| 책 번호 | #FFD700 (골드) |
| 책 제목 | #FFFFFF |
| 저자명 | #9CA3AF |
| 요약 | #E5E7EB |

### 타이포그래피

| 요소 | 크기 | 굵기 |
|------|------|------|
| 책 번호 | 72px | Bold (700) |
| 책 제목 | 44px | Bold (700) |
| 저자명 | 26px | Medium (500) |
| 요약 | 26px | Regular (400) |

## 사용법

### 책 소개 슬라이드 생성

```bash
python .claude/skills/frontend-design/scripts/generate_book_slide.py \
  --number 1 \
  --title "책 제목" \
  --author "저자명" \
  --summary "한줄 요약 텍스트" \
  --cover-url "https://image.aladin.co.kr/..." \
  --theme midnight_gold \
  --output output/instagram_02_book1.png
```

### 파라미터

| 파라미터 | 필수 | 설명 |
|----------|------|------|
| `--number` | O | 책 번호 (1-5) |
| `--title` | O | 책 제목 (한국어) |
| `--author` | O | 저자명 |
| `--summary` | O | 한줄 요약 |
| `--cover-url` | O | 알라딘 표지 이미지 URL |
| `--output` | O | 출력 파일 경로 |
| `--theme` | X | 테마 (기본: midnight_gold) |

### 반환값

```json
{
  "status": "success",
  "output_path": "output/instagram_02_book1.png",
  "message": "이미지가 성공적으로 생성되었습니다"
}
```

## 테마 목록

| 테마 ID | 배경 | 포인트 색상 |
|---------|------|-------------|
| `midnight_gold` | #0a0a0a → #1a1a2e | #FFD700 (골드) |
| `deep_ocean` | #0A1628 → #1a3050 | #4FC3F7 (스카이블루) |
| `royal_purple` | #1A0A2E → #351d58 | #BB86FC (퍼플) |
| `forest_night` | #0D1A0D → #1a321a | #4ADE80 (민트그린) |

## 레이아웃

```
┌─────────────────────────────────────┐
│            Safe Area (135px)         │
├─────────────────────────────────────┤
│  ┌─────────┐                        │
│  │         │    01                  │
│  │  책     │                        │
│  │  표지   │    책 제목             │
│  │  이미지 │    저자명              │
│  │         │                        │
│  │  (45%)  │    한줄 요약 텍스트    │
│  └─────────┘    (55%)               │
├─────────────────────────────────────┤
│            Safe Area (135px)         │
└─────────────────────────────────────┘
```

## 장점

- **실제 표지 사용**: 알라딘 이미지를 `<img>` 태그로 정확히 삽입
- **픽셀 단위 제어**: 1080x1350px 정확한 크기
- **일관성**: 매번 동일한 디자인 보장
- **한글 폰트**: Pretendard 정확히 적용
