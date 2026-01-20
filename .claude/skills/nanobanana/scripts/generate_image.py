#!/usr/bin/env python3
"""
Nanobanana 3.0 Pro - Instagram 이미지 생성 스크립트

Google Gemini API (gemini-2.0-flash-exp)를 사용하여
인스타그램용 이미지를 생성합니다.

사용법:
    # 표지 이미지 생성
    python generate_image.py cover --celebrity "일론 머스크" --title "일론 머스크가 추천하는 책 5권" --theme midnight_gold --output output/instagram_01_cover.png

    # 책 소개 이미지 생성
    python generate_image.py book --number 1 --book-title "제로 투 원" --author "피터 틸" --summary "독점 기업을 만드는 스타트업의 비밀" --cover-url "https://..." --theme midnight_gold --output output/instagram_02_book1.png

    # CTA 이미지 생성
    python generate_image.py cta --main-text "더 많은 책 추천이 궁금하다면" --sub-text "매주 새로운 도서 추천을 받아보세요" --action "팔로우하기" --theme midnight_gold --output output/instagram_07_cta.png

    # 범용 프롬프트 이미지 생성
    python generate_image.py prompt --prompt "프롬프트 내용" --output output/image.png

API 키 설정:
    config/secrets.json 파일에 GEMINI_API_KEY 설정
    또는 GEMINI_API_KEY 환경변수 설정

이미지 사양:
    - 크기: 1080 x 1350px (인스타그램 4:5)
    - Safe Area: 상하 135px
    - 콘텐츠 영역: 1080 x 1080px
"""

import os
import sys
import json
import argparse
import base64
from datetime import datetime

try:
    from google import genai
    from google.genai import types
except ImportError:
    print(json.dumps({
        "status": "error",
        "code": "MISSING_PACKAGE",
        "message": "google-genai 패키지가 설치되지 않았습니다. 'pip install google-genai' 명령으로 설치해주세요."
    }, ensure_ascii=False))
    sys.exit(2)


# 색상 테마 정의
THEMES = {
    "midnight_gold": {
        "name": "Midnight Gold",
        "background": "#0D0D0D",
        "gradient": "#1A1A2E",
        "text_primary": "#FFFFFF",
        "text_secondary": "#B0B0B0",
        "accent": "#FFD700"
    },
    "deep_ocean": {
        "name": "Deep Ocean",
        "background": "#0A1628",
        "gradient": "#1E3A5F",
        "text_primary": "#F0F0F0",
        "text_secondary": "#94A3B8",
        "accent": "#4FC3F7"
    },
    "royal_purple": {
        "name": "Royal Purple",
        "background": "#1A0A2E",
        "gradient": "#2D1B4E",
        "text_primary": "#FFFFFF",
        "text_secondary": "#C4B5D4",
        "accent": "#BB86FC"
    },
    "forest_night": {
        "name": "Forest Night",
        "background": "#0D1A0D",
        "gradient": "#1A2F1A",
        "text_primary": "#FFFFFF",
        "text_secondary": "#A8C5A8",
        "accent": "#4ADE80"
    }
}


def load_api_key(key_name: str) -> str:
    """config/secrets.json 또는 환경변수에서 API 키 로드"""
    # 1. 환경변수 확인
    api_key = os.environ.get(key_name)
    if api_key:
        return api_key

    # 2. config/secrets.json 파일 확인
    config_paths = [
        os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'config', 'secrets.json'),
        os.path.join(os.getcwd(), 'config', 'secrets.json'),
        'config/secrets.json'
    ]

    for config_path in config_paths:
        config_path = os.path.normpath(config_path)
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    if key_name in config and config[key_name]:
                        return config[key_name]
            except (json.JSONDecodeError, IOError):
                continue

    return None


def get_client():
    """Gemini API 클라이언트 생성"""
    api_key = load_api_key('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY가 설정되지 않았습니다. config/secrets.json 파일에 설정하거나 환경변수를 설정해주세요.")
    return genai.Client(api_key=api_key)


def build_cover_prompt(celebrity: str, title: str, theme: dict, celebrity_image_url: str = None) -> str:
    """표지 이미지 프롬프트 생성"""
    prompt = f"""Create a stunning Instagram cover image for a book recommendation carousel.

IMAGE SPECIFICATIONS:
- Size: 1080x1350 pixels (Instagram portrait 4:5 ratio)
- Keep important content within the center area, leaving margins at top and bottom

LAYOUT:
- Full bleed background with celebrity portrait
- Dark gradient overlay from bottom to top
- Main title positioned in lower third

BACKGROUND:
- Feature a professional portrait of {celebrity}
- Apply cinematic color grading
- Dark vignette effect around edges
- Slightly blurred background treatment

TEXT ELEMENTS:
- Main title: "{title}"
  - Font: Bold sans-serif
  - Size: Large and prominent
  - Color: {theme['text_primary']}
  - Position: Center-bottom
  - Add subtle drop shadow for depth

- Accent: Add a subtle {theme['accent']} colored line or glow under the title

COLOR SCHEME:
- Background overlay: Gradient from {theme['background']} to {theme['gradient']}
- Primary text: {theme['text_primary']}
- Accent color: {theme['accent']}

VISUAL STYLE:
- Luxurious, editorial magazine aesthetic
- High contrast between text and background
- Minimal design with maximum impact
- Professional and trustworthy feel
- Korean text must be rendered clearly and correctly

CRITICAL REQUIREMENTS:
1. Background must be EDGE-TO-EDGE - no white borders or margins around the image
2. Do NOT add any frame, border, or outline around the image
3. Do NOT include pixel measurements, guidelines, or technical annotations
4. The dark background/gradient must fill the ENTIRE canvas to all four edges
The image must be clean, polished, and ready for immediate Instagram posting."""

    return prompt


def build_book_prompt(number: int, book_title: str, author: str, summary: str,
                      theme: dict, cover_url: str = None) -> str:
    """책 소개 이미지 프롬프트 생성"""
    number_str = f"{number:02d}"

    # 책 표지 관련 지시
    if cover_url:
        cover_instruction = f"""BOOK COVER (Left Side):
- Use the actual book cover image from this URL: {cover_url}
- DO NOT create, generate, or imagine a book cover - use ONLY the real cover from the URL
- Position: Left-center, vertically centered
- Add realistic subtle drop shadow
- Slight 3D perspective tilt for depth"""
    else:
        cover_instruction = """BOOK COVER (Left Side):
- Show a simple placeholder with the book title text on a solid color background
- DO NOT imagine or create a fictional book cover design
- Position: Left-center, vertically centered
- Add realistic subtle drop shadow"""

    prompt = f"""Create a clean Instagram slide for book introduction.

*** ABSOLUTE REQUIREMENTS - READ CAREFULLY ***
- The background color ({theme['background']}) MUST fill 100% of the canvas
- There must be ZERO white pixels anywhere on the edges
- NO borders, NO margins, NO frames, NO white space AT ALL
- The dark background goes from edge to edge, corner to corner
- If you add ANY white border or margin, the image is REJECTED

IMAGE SPECIFICATIONS:
- Size: 1080x1350 pixels (Instagram portrait 4:5 ratio)
- Background: {theme['background']} filling EVERY PIXEL of the canvas

LAYOUT:
- Left side: Book cover area (about 40% width)
- Right side: Text content area (about 60% width)
- All elements vertically centered

BACKGROUND:
- Color: {theme['background']} with subtle gradient to {theme['gradient']}
- THIS IS CRITICAL: The background MUST touch ALL FOUR EDGES
- Top edge: dark background
- Bottom edge: dark background
- Left edge: dark background
- Right edge: dark background
- NO WHITE ANYWHERE

{cover_instruction}

TEXT CONTENT (Right Side):
- Book number: "{number_str}"
  - Font: Bold sans-serif, very large
  - Color: {theme['accent']}

- Book title: "{book_title}"
  - Font: Bold sans-serif, large
  - Color: {theme['text_primary']}

- Author: "{author}"
  - Font: Medium weight sans-serif
  - Color: {theme['text_secondary']}

- Summary: "{summary}"
  - Font: Medium weight sans-serif
  - Color: {theme['text_primary']}
  - Maximum 3 lines

COLOR SCHEME:
- Background: {theme['background']} (MUST BE EDGE-TO-EDGE, NO EXCEPTIONS)
- Primary text: {theme['text_primary']}
- Secondary text: {theme['text_secondary']}
- Accent: {theme['accent']}

*** FINAL CHECKLIST ***
✓ Dark background covers 100% of canvas?
✓ Zero white borders or margins?
✓ No frames or outlines?
✓ Background touches all 4 edges?
If any answer is NO, fix it before outputting the image."""

    return prompt


def build_cta_prompt(main_text: str, sub_text: str, action: str, theme: dict) -> str:
    """CTA 이미지 프롬프트 생성"""
    prompt = f"""Create a compelling Call-to-Action Instagram slide.

IMAGE SPECIFICATIONS:
- Size: 1080x1350 pixels (Instagram portrait 4:5 ratio)
- Keep all content within the center area with comfortable margins

LAYOUT:
- Centered content layout
- All elements stacked vertically in center

BACKGROUND:
- Solid color: {theme['background']}
- Subtle gradient to {theme['gradient']}
- Optional: Very subtle texture or pattern

MAIN CONTENT (All Centered):
1. Icon/Visual Element:
   - Simple bookmark or heart icon
   - Color: {theme['accent']}
   - Position: Center-top of content area

2. Main CTA Text: "{main_text}"
   - Font: Bold sans-serif, large
   - Color: {theme['text_primary']}
   - Center aligned
   - Below icon

3. Sub Text: "{sub_text}"
   - Font: Medium weight sans-serif
   - Color: {theme['text_secondary']}
   - Center aligned
   - Below main text

4. Action Button: "{action}"
   - Font: Bold sans-serif
   - Color: {theme['accent']}
   - Pill-shaped button style with border
   - Below sub text

COLOR SCHEME:
- Background: {theme['background']} to {theme['gradient']}
- Primary text: {theme['text_primary']}
- Secondary text: {theme['text_secondary']}
- Accent/Button: {theme['accent']}

VISUAL STYLE:
- Inviting and friendly
- Clear call-to-action
- Consistent with carousel theme
- Encourages engagement
- Korean text must be rendered clearly and correctly

CRITICAL REQUIREMENTS:
1. Background must be EDGE-TO-EDGE - no white borders or margins around the image
2. Do NOT add any frame, border, or outline around the image
3. Do NOT include pixel measurements, guidelines, or technical annotations
4. The dark background/gradient must fill the ENTIRE canvas to all four edges
5. Must be CONSISTENT with other slides in the carousel series
The image must be clean, polished, and ready for immediate Instagram posting."""

    return prompt


def generate_image(prompt: str, output_path: str, reference_image_url: str = None) -> dict:
    """Gemini API를 사용하여 이미지 생성"""
    try:
        client = get_client()

        # 생성 설정
        config = types.GenerateContentConfig(
            response_modalities=['IMAGE', 'TEXT'],
        )

        # 참조 이미지가 있는 경우
        contents = [prompt]

        # 이미지 생성 요청
        # 사용 가능한 모델: nano-banana-pro-preview, gemini-2.5-flash-image
        response = client.models.generate_content(
            model="nano-banana-pro-preview",
            contents=contents,
            config=config
        )

        # 응답에서 이미지 추출
        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                # 이미지 데이터 저장
                image_data = part.inline_data.data

                # 출력 디렉토리 확인
                output_dir = os.path.dirname(output_path)
                if output_dir and not os.path.exists(output_dir):
                    os.makedirs(output_dir)

                # 이미지 저장
                with open(output_path, 'wb') as f:
                    f.write(image_data)

                return {
                    "status": "success",
                    "output_path": output_path,
                    "message": f"이미지가 성공적으로 생성되었습니다: {output_path}"
                }

        return {
            "status": "error",
            "code": "NO_IMAGE",
            "message": "API 응답에 이미지가 포함되지 않았습니다."
        }

    except ValueError as e:
        return {
            "status": "error",
            "code": "CONFIG_ERROR",
            "message": str(e)
        }
    except Exception as e:
        return {
            "status": "error",
            "code": "API_ERROR",
            "message": f"이미지 생성 중 오류 발생: {str(e)}"
        }


def main():
    parser = argparse.ArgumentParser(description='Nanobanana 3.0 Pro - Instagram 이미지 생성')
    subparsers = parser.add_subparsers(dest='command', help='명령어')

    # 표지 이미지 명령
    cover_parser = subparsers.add_parser('cover', help='표지 이미지 생성')
    cover_parser.add_argument('--celebrity', required=True, help='유명인 이름')
    cover_parser.add_argument('--celebrity-image', help='유명인 이미지 URL (선택)')
    cover_parser.add_argument('--title', required=True, help='메인 타이틀')
    cover_parser.add_argument('--theme', default='midnight_gold', choices=THEMES.keys(), help='색상 테마')
    cover_parser.add_argument('--output', required=True, help='출력 파일 경로')

    # 책 소개 이미지 명령
    book_parser = subparsers.add_parser('book', help='책 소개 이미지 생성')
    book_parser.add_argument('--number', type=int, required=True, help='책 번호 (1-5)')
    book_parser.add_argument('--book-title', required=True, help='책 제목')
    book_parser.add_argument('--author', required=True, help='저자')
    book_parser.add_argument('--summary', required=True, help='한줄 요약')
    book_parser.add_argument('--cover-url', help='책 표지 이미지 URL (선택)')
    book_parser.add_argument('--theme', default='midnight_gold', choices=THEMES.keys(), help='색상 테마')
    book_parser.add_argument('--output', required=True, help='출력 파일 경로')

    # CTA 이미지 명령
    cta_parser = subparsers.add_parser('cta', help='CTA 이미지 생성')
    cta_parser.add_argument('--main-text', required=True, help='메인 CTA 문구')
    cta_parser.add_argument('--sub-text', required=True, help='서브 문구')
    cta_parser.add_argument('--action', required=True, help='행동 유도 문구')
    cta_parser.add_argument('--theme', default='midnight_gold', choices=THEMES.keys(), help='색상 테마')
    cta_parser.add_argument('--output', required=True, help='출력 파일 경로')

    # 범용 프롬프트 명령
    prompt_parser = subparsers.add_parser('prompt', help='프롬프트로 이미지 생성')
    prompt_parser.add_argument('--prompt', required=True, help='이미지 생성 프롬프트')
    prompt_parser.add_argument('--output', required=True, help='출력 파일 경로')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # 테마 가져오기
    theme = THEMES.get(getattr(args, 'theme', 'midnight_gold'), THEMES['midnight_gold'])

    # 명령어에 따른 처리
    if args.command == 'cover':
        prompt = build_cover_prompt(
            celebrity=args.celebrity,
            title=args.title,
            theme=theme,
            celebrity_image_url=getattr(args, 'celebrity_image', None)
        )
        result = generate_image(prompt, args.output)

    elif args.command == 'book':
        prompt = build_book_prompt(
            number=args.number,
            book_title=args.book_title,
            author=args.author,
            summary=args.summary,
            theme=theme,
            cover_url=getattr(args, 'cover_url', None)
        )
        result = generate_image(prompt, args.output)

    elif args.command == 'cta':
        prompt = build_cta_prompt(
            main_text=args.main_text,
            sub_text=args.sub_text,
            action=args.action,
            theme=theme
        )
        result = generate_image(prompt, args.output)

    elif args.command == 'prompt':
        result = generate_image(args.prompt, args.output)

    # 결과 출력
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # Exit code 설정
    if result['status'] == 'success':
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
