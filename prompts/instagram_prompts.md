# Instagram 이미지 프롬프트 템플릿

nanobanana 3.0 pro를 사용하여 인스타그램 캐러셀 이미지를 생성할 때 사용하는 프롬프트 템플릿입니다.

---

## 공통 스타일 설정

### 기본 이미지 스펙
```
--size 1080x1350
--format png
--quality high
```

### 색상 테마 변수
사용할 테마를 선택하여 `{{THEME}}` 부분에 적용합니다.

**Midnight Gold (기본 권장):**
```
background: deep black (#0D0D0D) with subtle gradient to #1A1A2E
text_primary: pure white (#FFFFFF)
text_secondary: light gray (#B0B0B0)
accent: gold (#FFD700)
```

**Deep Ocean:**
```
background: navy black (#0A1628) with gradient to #1E3A5F
text_primary: off-white (#F0F0F0)
text_secondary: slate (#94A3B8)
accent: sky blue (#4FC3F7)
```

**Royal Purple:**
```
background: dark purple (#1A0A2E) with gradient to #2D1B4E
text_primary: white (#FFFFFF)
text_secondary: lavender (#C4B5D4)
accent: light purple (#BB86FC)
```

---

## 1. 표지 이미지 프롬프트 템플릿

### 템플릿
```
Create a captivating Instagram cover image for a book recommendation carousel.

LAYOUT:
- Size: 1080x1350 pixels (Instagram portrait)
- Full bleed background image of {{CELEBRITY_NAME}}
- Dark gradient overlay from bottom (80% opacity) fading to top (30% opacity)
- Text positioned in lower third of image

BACKGROUND:
- Use this image as background: {{CELEBRITY_IMAGE_URL}}
- High-quality photograph of {{CELEBRITY_NAME}}
- Slightly blurred or with cinematic treatment
- Dark vignette effect around edges

TEXT ELEMENTS:
- Main title: "{{MAIN_TITLE}}"
  - Font: Pretendard Bold, 70pt
  - Color: {{TEXT_PRIMARY}}
  - Position: Center-bottom area
  - Slight drop shadow for depth

- Subtitle (optional): "{{SUBTITLE}}"
  - Font: Pretendard Medium, 28pt
  - Color: {{TEXT_SECONDARY}}
  - Below main title

VISUAL STYLE:
- Luxurious, editorial magazine feel
- High contrast between text and background
- Minimal design, maximum impact
- Professional and trustworthy aesthetic

MOOD:
- Inspiring, aspirational
- Clean and sophisticated
- Draws viewer to swipe right
```

### 변수 설명
| 변수 | 설명 | 예시 |
|------|------|------|
| `{{CELEBRITY_NAME}}` | 유명인 이름 | 일론 머스크 |
| `{{CELEBRITY_IMAGE_URL}}` | 유명인 이미지 URL (WebSearch로 검색) | https://example.com/elon.jpg |
| `{{MAIN_TITLE}}` | 메인 제목 | "일론 머스크가 추천하는 책 5권" |
| `{{SUBTITLE}}` | 부제목 (선택) | "성공의 비밀이 담긴 필독서" |
| `{{TEXT_PRIMARY}}` | 주 텍스트 색상 | #FFFFFF |
| `{{TEXT_SECONDARY}}` | 부 텍스트 색상 | #B0B0B0 |

### 유명인 이미지 검색 방법
WebSearch 도구를 사용하여 이미지를 검색합니다:
```
검색어 예시:
- "[유명인 이름] 고화질 사진"
- "[유명인 이름] official photo"
- "[유명인 이름] portrait HD"
- "[Celebrity Name] press photo"

선정 기준:
1. 고화질 (최소 1080px 이상)
2. 정면 또는 측면 상반신 사진
3. 배경이 단순하거나 어두운 사진 우선
4. 공식 홍보 사진, 인터뷰 사진 우선
```

### 예시 프롬프트
```
Create a captivating Instagram cover image for a book recommendation carousel.

LAYOUT:
- Size: 1080x1350 pixels (Instagram portrait)
- Full bleed background image of Elon Musk
- Dark gradient overlay from bottom (80% opacity) fading to top (30% opacity)
- Text positioned in lower third of image

BACKGROUND:
- Use this image as background: https://example.com/elon_musk_portrait.jpg
- High-quality photograph of Elon Musk in professional setting
- Slightly blurred or with cinematic treatment
- Dark vignette effect around edges

TEXT ELEMENTS:
- Main title: "일론 머스크가 추천하는 책 5권"
  - Font: Pretendard Bold, 70pt
  - Color: #FFFFFF
  - Position: Center-bottom area
  - Slight drop shadow for depth

VISUAL STYLE:
- Luxurious, editorial magazine feel
- High contrast between text and background
- Minimal design, maximum impact
- Deep black (#0D0D0D) gradient overlay
- Gold (#FFD700) subtle accent line under title
```

---

## 2-6. 본문 이미지 프롬프트 템플릿 (책 소개)

### 템플릿
```
Create a clean Instagram slide for book introduction.

LAYOUT:
- Size: 1080x1350 pixels
- Left side (40%): Book cover image area
- Right side (60%): Text content area
- Generous padding: 60px all sides

BACKGROUND:
- Solid color: {{BACKGROUND_COLOR}}
- Subtle gradient: {{GRADIENT}}
- Clean and minimal

BOOK COVER (Left):
- Position: Left-center, vertically centered
- Size: Approximately 350x500px
- Realistic book cover of "{{BOOK_TITLE}}" by {{AUTHOR}}
- Subtle drop shadow (15px blur, 20% opacity, offset 10px)
- Slight 3D perspective tilt (optional)

TEXT CONTENT (Right):
- Book number: "{{NUMBER}}"
  - Font: Pretendard Bold, 90pt
  - Color: {{ACCENT_COLOR}}
  - Position: Top-right of text area

- Book title: "{{BOOK_TITLE}}"
  - Font: Pretendard Bold, 44pt
  - Color: {{TEXT_PRIMARY}}
  - Below number, with 40px gap
  - Max 2 lines

- Author: "{{AUTHOR}}"
  - Font: Pretendard Medium, 26pt
  - Color: {{TEXT_SECONDARY}}
  - Below title, with 16px gap

- Summary: "{{SUMMARY}}"
  - Font: Pretendard Medium, 28pt
  - Color: {{TEXT_PRIMARY}}
  - Below author, with 40px gap
  - Line height: 1.4
  - Max 3 lines

VISUAL STYLE:
- Clean, minimalist design
- Strong visual hierarchy
- Plenty of white space
- Easy to read at a glance
- Mobile-optimized text sizes
```

### 변수 설명
| 변수 | 설명 | 예시 |
|------|------|------|
| `{{NUMBER}}` | 책 번호 (01-05) | 01 |
| `{{BOOK_TITLE}}` | 책 제목 | 제로 투 원 |
| `{{AUTHOR}}` | 저자명 | 피터 틸 |
| `{{SUMMARY}}` | 한 줄 요약 | 독점 기업을 만드는 스타트업의 비밀 |
| `{{BACKGROUND_COLOR}}` | 배경색 | #0D0D0D |
| `{{GRADIENT}}` | 그라디언트 | linear-gradient(180deg, #0D0D0D, #1A1A2E) |
| `{{TEXT_PRIMARY}}` | 주 텍스트 색상 | #FFFFFF |
| `{{TEXT_SECONDARY}}` | 부 텍스트 색상 | #B0B0B0 |
| `{{ACCENT_COLOR}}` | 강조 색상 | #FFD700 |

### 예시 프롬프트 (책 1)
```
Create a clean Instagram slide for book introduction.

LAYOUT:
- Size: 1080x1350 pixels
- Left side (40%): Book cover image area
- Right side (60%): Text content area
- Generous padding: 60px all sides

BACKGROUND:
- Solid color: #0D0D0D
- Subtle gradient to #1A1A2E (bottom)
- Clean and minimal

BOOK COVER (Left):
- Position: Left-center, vertically centered
- Size: Approximately 350x500px
- Realistic book cover of "제로 투 원" by 피터 틸
- Subtle drop shadow (15px blur, 20% opacity)
- Book cover image: [ACTUAL_BOOK_COVER_URL]

TEXT CONTENT (Right):
- Book number: "01"
  - Font: Pretendard Bold, 90pt
  - Color: #FFD700 (gold)

- Book title: "제로 투 원"
  - Font: Pretendard Bold, 44pt
  - Color: #FFFFFF

- Author: "피터 틸"
  - Font: Pretendard Medium, 26pt
  - Color: #B0B0B0

- Summary: "독점 기업을 만드는 스타트업의 비밀을 담은 책"
  - Font: Pretendard Medium, 28pt
  - Color: #FFFFFF
  - Line height: 1.4

VISUAL STYLE:
- Clean, minimalist Midnight Gold theme
- Strong visual hierarchy with gold accent numbers
- Dark background with high contrast white text
```

---

## 7. CTA (행동 유도) 이미지 프롬프트 템플릿

### 템플릿
```
Create a compelling Call-to-Action Instagram slide.

LAYOUT:
- Size: 1080x1350 pixels
- Centered content layout
- Generous padding: 80px all sides

BACKGROUND:
- Color: {{BACKGROUND_COLOR}}
- Gradient: {{GRADIENT}}
- Optional: Subtle pattern or texture (very light, 5% opacity)

MAIN CONTENT (Centered):
- Icon/Visual element:
  - Simple bookmark, heart, or follow icon
  - Color: {{ACCENT_COLOR}}
  - Size: 80x80px
  - Position: Center-top area

- Main CTA text: "{{CTA_MAIN}}"
  - Font: Pretendard Bold, 52pt
  - Color: {{TEXT_PRIMARY}}
  - Center aligned
  - Below icon with 60px gap

- Sub text: "{{CTA_SUB}}"
  - Font: Pretendard Medium, 28pt
  - Color: {{TEXT_SECONDARY}}
  - Center aligned
  - Below main text with 24px gap

- Action prompt: "{{ACTION}}"
  - Font: Pretendard Bold, 32pt
  - Color: {{ACCENT_COLOR}}
  - Optional: Pill-shaped button style background
  - Below sub text with 60px gap

FOOTER (Optional):
- Account handle or branding
- Font: Pretendard Medium, 20pt
- Color: {{TEXT_SECONDARY}}
- Position: Bottom center

VISUAL STYLE:
- Inviting and friendly
- Clear call-to-action
- Consistent with carousel theme
- Encourages engagement
```

### 변수 설명
| 변수 | 설명 | 예시 |
|------|------|------|
| `{{CTA_MAIN}}` | 메인 CTA 문구 | 더 많은 책 추천이 궁금하다면 |
| `{{CTA_SUB}}` | 서브 문구 | 매주 새로운 도서 추천을 받아보세요 |
| `{{ACTION}}` | 행동 유도 문구 | 팔로우하기 |
| `{{BACKGROUND_COLOR}}` | 배경색 | #0D0D0D |
| `{{GRADIENT}}` | 그라디언트 | linear-gradient(180deg, #0D0D0D, #1A1A2E) |
| `{{TEXT_PRIMARY}}` | 주 텍스트 색상 | #FFFFFF |
| `{{TEXT_SECONDARY}}` | 부 텍스트 색상 | #B0B0B0 |
| `{{ACCENT_COLOR}}` | 강조 색상 | #FFD700 |

### 예시 프롬프트
```
Create a compelling Call-to-Action Instagram slide.

LAYOUT:
- Size: 1080x1350 pixels
- Centered content layout
- Generous padding: 80px all sides

BACKGROUND:
- Color: #0D0D0D
- Gradient to #1A1A2E

MAIN CONTENT (Centered):
- Icon: Simple golden bookmark icon
  - Color: #FFD700
  - Size: 80x80px

- Main CTA text: "더 많은 책 추천이 궁금하다면"
  - Font: Pretendard Bold, 52pt
  - Color: #FFFFFF

- Sub text: "매주 새로운 도서 추천을 받아보세요"
  - Font: Pretendard Medium, 28pt
  - Color: #B0B0B0

- Action button: "팔로우하기"
  - Font: Pretendard Bold, 32pt
  - Color: #FFD700
  - Gold border pill button style

VISUAL STYLE:
- Midnight Gold theme consistency
- Clear and inviting call-to-action
- Minimal, focused design
```

---

## 빠른 참조: 테마별 컬러 코드

### Midnight Gold
| 용도 | 색상 코드 |
|------|----------|
| 배경 (메인) | #0D0D0D |
| 배경 (그라디언트) | #1A1A2E |
| 텍스트 (주) | #FFFFFF |
| 텍스트 (부) | #B0B0B0 |
| 강조/포인트 | #FFD700 |

### Deep Ocean
| 용도 | 색상 코드 |
|------|----------|
| 배경 (메인) | #0A1628 |
| 배경 (그라디언트) | #1E3A5F |
| 텍스트 (주) | #F0F0F0 |
| 텍스트 (부) | #94A3B8 |
| 강조/포인트 | #4FC3F7 |

### Royal Purple
| 용도 | 색상 코드 |
|------|----------|
| 배경 (메인) | #1A0A2E |
| 배경 (그라디언트) | #2D1B4E |
| 텍스트 (주) | #FFFFFF |
| 텍스트 (부) | #C4B5D4 |
| 강조/포인트 | #BB86FC |

### Forest Night
| 용도 | 색상 코드 |
|------|----------|
| 배경 (메인) | #0D1A0D |
| 배경 (그라디언트) | #1A2F1A |
| 텍스트 (주) | #FFFFFF |
| 텍스트 (부) | #A8C5A8 |
| 강조/포인트 | #4ADE80 |

---

## 사용 방법

1. 테마 선택 (Midnight Gold 권장)
2. 각 이미지 유형에 맞는 템플릿 복사
3. `{{변수}}` 부분을 실제 값으로 치환
4. nanobanana 3.0 pro에 프롬프트 입력
5. 생성된 이미지 검토 및 조정

### nanobanana 명령어 예시
```bash
# 표지 이미지
nanobanana generate --model 3.0-pro --prompt "[표지 프롬프트]" --output "output/instagram_01_cover.png" --size 1080x1350

# 본문 이미지 (책 1~5)
nanobanana generate --model 3.0-pro --prompt "[본문 프롬프트]" --output "output/instagram_02_book1.png" --size 1080x1350

# CTA 이미지
nanobanana generate --model 3.0-pro --prompt "[CTA 프롬프트]" --output "output/instagram_07_cta.png" --size 1080x1350
```
