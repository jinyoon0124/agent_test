# Nanobanana 3.0 Pro Skill

Google Gemini API를 사용하여 인스타그램용 이미지를 생성합니다.

## 트리거

다음 요청 시 이 스킬을 사용합니다:
- "이미지 생성해줘"
- "인스타그램 이미지 만들어줘"
- "표지 이미지 생성"
- "책 소개 이미지 생성"
- "CTA 이미지 생성"

## 사전 요구사항

### 1. 환경변수 설정
```bash
export GEMINI_API_KEY="your_api_key_here"
```
Google AI Studio에서 API 키 발급: https://aistudio.google.com/apikey

### 2. Python 패키지 설치
```bash
pip install google-genai
```

## 이미지 사양

```
┌─────────────────────────────────────┐
│         Safe Area (135px)           │  ← 상단 여백
├─────────────────────────────────────┤
│                                     │
│         콘텐츠 영역                  │
│         1080 x 1080px               │
│                                     │
├─────────────────────────────────────┤
│         Safe Area (135px)           │  ← 하단 여백
└─────────────────────────────────────┘
        전체 크기: 1080 x 1350px
```

| 항목 | 값 |
|------|-----|
| 전체 크기 | 1080 x 1350px |
| 비율 | 4:5 (인스타그램 세로형) |
| Safe Area | 상하 각 135px |
| 콘텐츠 영역 | 1080 x 1080px |
| 내부 패딩 | 최소 60px |

## 사용 가능한 색상 테마

| 테마 ID | 이름 | 배경 | 포인트 |
|---------|------|------|--------|
| `midnight_gold` | Midnight Gold | #0D0D0D | #FFD700 (골드) |
| `deep_ocean` | Deep Ocean | #0A1628 | #4FC3F7 (스카이블루) |
| `royal_purple` | Royal Purple | #1A0A2E | #BB86FC (퍼플) |
| `forest_night` | Forest Night | #0D1A0D | #4ADE80 (민트그린) |

## 명령어

### 1. 표지 이미지 생성

유명인 배경 + 타이틀 텍스트가 포함된 표지 이미지를 생성합니다.

```bash
python .claude/skills/nanobanana/scripts/generate_image.py cover \
  --celebrity "유명인 이름" \
  --title "메인 타이틀" \
  --theme midnight_gold \
  --output output/instagram_01_cover.png
```

**파라미터:**
| 파라미터 | 필수 | 설명 |
|----------|------|------|
| `--celebrity` | O | 유명인 이름 |
| `--celebrity-image` | X | 유명인 이미지 URL (프롬프트에 참조) |
| `--title` | O | 메인 타이틀 문구 |
| `--theme` | X | 색상 테마 (기본: midnight_gold) |
| `--output` | O | 출력 파일 경로 |

### 2. 책 소개 이미지 생성

책 표지 + 정보가 포함된 슬라이드 이미지를 생성합니다.

```bash
python .claude/skills/nanobanana/scripts/generate_image.py book \
  --number 1 \
  --book-title "책 제목" \
  --author "저자명" \
  --summary "한줄 요약" \
  --theme midnight_gold \
  --output output/instagram_02_book1.png
```

**파라미터:**
| 파라미터 | 필수 | 설명 |
|----------|------|------|
| `--number` | O | 책 번호 (1-5) |
| `--book-title` | O | 책 제목 |
| `--author` | O | 저자명 |
| `--summary` | O | 한줄 요약 (30자 내외) |
| `--cover-url` | X | 책 표지 이미지 URL |
| `--theme` | X | 색상 테마 (기본: midnight_gold) |
| `--output` | O | 출력 파일 경로 |

### 3. CTA 이미지 생성

팔로우 유도 문구가 포함된 마지막 슬라이드를 생성합니다.

```bash
python .claude/skills/nanobanana/scripts/generate_image.py cta \
  --main-text "더 많은 책 추천이 궁금하다면" \
  --sub-text "매주 새로운 도서 추천을 받아보세요" \
  --action "팔로우하기" \
  --theme midnight_gold \
  --output output/instagram_07_cta.png
```

**파라미터:**
| 파라미터 | 필수 | 설명 |
|----------|------|------|
| `--main-text` | O | 메인 CTA 문구 |
| `--sub-text` | O | 서브 문구 |
| `--action` | O | 행동 유도 버튼 텍스트 |
| `--theme` | X | 색상 테마 (기본: midnight_gold) |
| `--output` | O | 출력 파일 경로 |

### 4. 범용 프롬프트 이미지 생성

커스텀 프롬프트로 이미지를 생성합니다.

```bash
python .claude/skills/nanobanana/scripts/generate_image.py prompt \
  --prompt "이미지 생성 프롬프트" \
  --output output/custom_image.png
```

## 출력 형식

### 성공 시
```json
{
  "status": "success",
  "output_path": "output/instagram_01_cover.png",
  "message": "이미지가 성공적으로 생성되었습니다: output/instagram_01_cover.png"
}
```

### 실패 시
```json
{
  "status": "error",
  "code": "API_ERROR",
  "message": "에러 메시지"
}
```

## 인스타그램 캐러셀 생성 워크플로우

7장의 인스타그램 캐러셀 이미지를 생성하는 전체 워크플로우:

```bash
# 1. 표지 이미지
python .claude/skills/nanobanana/scripts/generate_image.py cover \
  --celebrity "일론 머스크" \
  --title "일론 머스크가 추천하는 책 5권" \
  --theme midnight_gold \
  --output output/instagram_01_cover.png

# 2-6. 책 소개 이미지 (5권)
python .claude/skills/nanobanana/scripts/generate_image.py book \
  --number 1 --book-title "제로 투 원" --author "피터 틸" \
  --summary "독점 기업을 만드는 스타트업의 비밀" \
  --theme midnight_gold --output output/instagram_02_book1.png

python .claude/skills/nanobanana/scripts/generate_image.py book \
  --number 2 --book-title "책 제목 2" --author "저자 2" \
  --summary "요약 2" \
  --theme midnight_gold --output output/instagram_03_book2.png

# ... (책 3, 4, 5 반복)

# 7. CTA 이미지
python .claude/skills/nanobanana/scripts/generate_image.py cta \
  --main-text "더 많은 책 추천이 궁금하다면" \
  --sub-text "매주 새로운 도서 추천을 받아보세요" \
  --action "팔로우하기" \
  --theme midnight_gold \
  --output output/instagram_07_cta.png
```

## 주의사항

1. **API 키**: `GEMINI_API_KEY` 환경변수가 반드시 설정되어 있어야 합니다.
2. **한글 렌더링**: 프롬프트에 한글 텍스트 정확한 렌더링을 요청했지만, AI 생성 특성상 완벽하지 않을 수 있습니다.
3. **일관성**: 같은 테마를 사용해도 이미지 간 스타일 차이가 있을 수 있습니다.
4. **API 제한**: Gemini API 사용량 제한에 주의하세요.
5. **출력 디렉토리**: 출력 경로의 디렉토리가 없으면 자동으로 생성됩니다.
