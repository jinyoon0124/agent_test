#!/usr/bin/env python3
"""
Frontend Design Skill - Book Slide Generator
HTML/CSS 템플릿을 사용하여 인스타그램 책 소개 이미지 생성
Playwright를 사용하여 HTML → PNG 변환
"""

import argparse
import json
import os
import sys
import asyncio
import base64
import urllib.request
from pathlib import Path

# 스크립트 디렉토리
SCRIPT_DIR = Path(__file__).parent
TEMPLATE_DIR = SCRIPT_DIR.parent / "templates"
TEMPLATE_FILE = TEMPLATE_DIR / "book_slide.html"


def load_template():
    """HTML 템플릿 로드"""
    with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
        return f.read()


def download_image_as_base64(url: str) -> str:
    """이미지를 다운로드하여 base64 data URI로 변환"""
    try:
        # User-Agent 헤더 추가 (일부 서버에서 필요)
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        with urllib.request.urlopen(req, timeout=10) as response:
            image_data = response.read()
            # Content-Type 확인
            content_type = response.headers.get('Content-Type', 'image/jpeg')
            if 'jpeg' in content_type or 'jpg' in content_type:
                mime_type = 'image/jpeg'
            elif 'png' in content_type:
                mime_type = 'image/png'
            elif 'gif' in content_type:
                mime_type = 'image/gif'
            elif 'webp' in content_type:
                mime_type = 'image/webp'
            else:
                mime_type = 'image/jpeg'  # 기본값

            base64_data = base64.b64encode(image_data).decode('utf-8')
            return f"data:{mime_type};base64,{base64_data}"
    except Exception as e:
        print(f"  [경고] 이미지 다운로드 실패: {url} - {e}", file=sys.stderr)
        return url  # 실패 시 원본 URL 반환


def render_template(template: str, data: dict) -> str:
    """템플릿에 데이터 적용"""
    html = template
    html = html.replace("{{NUMBER}}", f"{data['number']:02d}")
    html = html.replace("{{TITLE}}", data["title"])
    html = html.replace("{{AUTHOR}}", data["author"])
    html = html.replace("{{SUMMARY}}", data["summary"])

    # 이미지를 base64로 변환하여 삽입
    cover_url = data["cover_url"]
    if cover_url.startswith("http"):
        print(f"  [이미지 다운로드 중] {cover_url[:60]}...")
        cover_url = download_image_as_base64(cover_url)
    html = html.replace("{{COVER_URL}}", cover_url)

    html = html.replace("{{THEME}}", data.get("theme", "midnight_gold"))
    return html


async def html_to_png(html_content: str, output_path: str):
    """Playwright를 사용하여 HTML을 PNG로 변환"""
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        return {
            "status": "error",
            "message": "playwright 패키지가 설치되지 않았습니다. 'pip install playwright && playwright install chromium'을 실행하세요."
        }

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1080, "height": 1350})

        # HTML 내용 로드
        await page.set_content(html_content, wait_until="networkidle")

        # 폰트 로딩 대기
        await page.wait_for_timeout(1000)

        # 스크린샷 저장
        await page.screenshot(path=output_path, type="png")

        await browser.close()

    return {"status": "success", "output_path": output_path}


def generate_book_slide(
    number: int,
    title: str,
    author: str,
    summary: str,
    cover_url: str,
    output_path: str,
    theme: str = "midnight_gold"
) -> dict:
    """책 소개 슬라이드 이미지 생성"""

    # 출력 디렉토리 생성
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # 템플릿 로드 및 렌더링
    template = load_template()
    data = {
        "number": number,
        "title": title,
        "author": author,
        "summary": summary,
        "cover_url": cover_url,
        "theme": theme
    }
    html_content = render_template(template, data)

    # HTML을 PNG로 변환
    result = asyncio.run(html_to_png(html_content, output_path))

    if result["status"] == "success":
        return {
            "status": "success",
            "output_path": output_path,
            "message": f"이미지가 성공적으로 생성되었습니다: {output_path}"
        }
    else:
        return result


def main():
    parser = argparse.ArgumentParser(description="책 소개 슬라이드 이미지 생성")
    parser.add_argument("--number", type=int, required=True, help="책 번호 (1-5)")
    parser.add_argument("--title", required=True, help="책 제목")
    parser.add_argument("--author", required=True, help="저자명")
    parser.add_argument("--summary", required=True, help="한줄 요약")
    parser.add_argument("--cover-url", required=True, help="책 표지 이미지 URL")
    parser.add_argument("--output", required=True, help="출력 파일 경로")
    parser.add_argument("--theme", default="midnight_gold",
                       choices=["midnight_gold", "deep_ocean", "royal_purple", "forest_night"],
                       help="색상 테마")

    args = parser.parse_args()

    result = generate_book_slide(
        number=args.number,
        title=args.title,
        author=args.author,
        summary=args.summary,
        cover_url=args.cover_url,
        output_path=args.output,
        theme=args.theme
    )

    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["status"] == "success" else 1)


if __name__ == "__main__":
    main()
