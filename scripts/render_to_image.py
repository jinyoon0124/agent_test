#!/usr/bin/env python3
"""
Playwright를 사용하여 HTML을 PNG 이미지로 렌더링하는 스크립트

사용법:
    python render_to_image.py "input.html" "output.png"

요구사항:
    - playwright 설치: pip install playwright
    - 브라우저 설치: playwright install chromium

설정:
    - Viewport: 1080 x 1350 (인스타그램 세로형)
    - Device scale factor: 2 (고해상도)

Exit codes:
    0: 성공
    1: 렌더링 실패
"""

import os
import sys
import asyncio


async def render_html_to_image(html_path: str, output_path: str) -> dict:
    """HTML 파일을 PNG 이미지로 렌더링"""

    try:
        from playwright.async_api import async_playwright
    except ImportError:
        return {
            "status": "error",
            "code": "IMPORT_ERROR",
            "message": "playwright가 설치되지 않았습니다. 'pip install playwright && playwright install chromium'을 실행하세요."
        }

    # 입력 파일 확인
    if not os.path.exists(html_path):
        return {
            "status": "error",
            "code": "FILE_NOT_FOUND",
            "message": f"HTML 파일을 찾을 수 없습니다: {html_path}"
        }

    # 출력 디렉토리 확인 및 생성
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        async with async_playwright() as p:
            # Chromium 브라우저 시작
            browser = await p.chromium.launch()

            # 새 페이지 생성 (인스타그램 세로형 사이즈)
            page = await browser.new_page(
                viewport={'width': 1080, 'height': 1350},
                device_scale_factor=2  # 고해상도를 위해 2배
            )

            # HTML 파일 로드
            abs_html_path = os.path.abspath(html_path)
            await page.goto(f'file://{abs_html_path}')

            # 폰트 로딩 등을 위해 잠시 대기
            await page.wait_for_timeout(1000)

            # 스크린샷 촬영
            await page.screenshot(
                path=output_path,
                full_page=False,
                type='png'
            )

            await browser.close()

        # 출력 파일 확인
        if os.path.exists(output_path):
            file_size = os.path.getsize(output_path)
            return {
                "status": "success",
                "path": output_path,
                "size": file_size,
                "dimensions": "2160x2700 (1080x1350 @2x)"
            }
        else:
            return {
                "status": "error",
                "code": "OUTPUT_ERROR",
                "message": "이미지 파일이 생성되지 않았습니다."
            }

    except Exception as e:
        return {
            "status": "error",
            "code": "RENDER_ERROR",
            "message": f"렌더링 오류: {str(e)}"
        }


def main():
    # 인자 확인
    if len(sys.argv) < 3:
        print("사용법: python render_to_image.py \"input.html\" \"output.png\"")
        print("예시: python render_to_image.py \"design.html\" \"output/post.png\"")
        sys.exit(1)

    html_path = sys.argv[1]
    output_path = sys.argv[2]

    # 비동기 함수 실행
    result = asyncio.run(render_html_to_image(html_path, output_path))

    if result['status'] == 'success':
        print(f"성공: {result['path']}")
        print(f"크기: {result['size']} bytes")
        print(f"해상도: {result['dimensions']}")
        sys.exit(0)
    else:
        print(f"실패: {result['message']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
