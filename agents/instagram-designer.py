#!/usr/bin/env python3
"""
Instagram Designer Agent
수집된 도서 정보로 인스타그램 이미지 7장 생성

- 표지/CTA: nanobanana (Gemini API)
- 책 소개: frontend-design (HTML/CSS + Playwright)
"""

import json
import os
import subprocess
import sys

# Python 경로 (playwright 패키지가 설치된 경로)
PYTHON_PATH = "/Applications/Xcode.app/Contents/Developer/usr/bin/python3"

# 스크립트 경로
NANOBANANA_SCRIPT = "/Users/jinyoon/Development/agent_test/.claude/skills/nanobanana/scripts/generate_image.py"
FRONTEND_DESIGN_SCRIPT = "/Users/jinyoon/Development/agent_test/.claude/skills/frontend-design/scripts/generate_book_slide.py"
HISTORY_SCRIPT = "/Users/jinyoon/Development/agent_test/scripts/history_manager.py"


def load_book_info():
    """book_info.json 파일 로드"""
    input_file = "/Users/jinyoon/Development/agent_test/output/book_info.json"

    if not os.path.exists(input_file):
        return None

    with open(input_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def run_nanobanana(command_args):
    """nanobanana 스크립트 실행 (표지/CTA용)"""
    cmd = [PYTHON_PATH, NANOBANANA_SCRIPT] + command_args

    print(f"  [nanobanana] 실행: {' '.join(cmd[:5])}...")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode == 0:
            response = json.loads(result.stdout)
            return response
        else:
            print(f"  오류: {result.stderr}")
            return {"status": "error", "message": result.stderr}

    except subprocess.TimeoutExpired:
        return {"status": "error", "message": "타임아웃 (2분 초과)"}
    except json.JSONDecodeError:
        return {"status": "error", "message": f"JSON 파싱 오류: {result.stdout}"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def run_frontend_design(number, title, author, summary, cover_url, output_path, theme):
    """frontend-design 스크립트 실행 (책 소개용)"""
    cmd = [
        PYTHON_PATH, FRONTEND_DESIGN_SCRIPT,
        "--number", str(number),
        "--title", title,
        "--author", author,
        "--summary", summary,
        "--cover-url", cover_url,
        "--theme", theme,
        "--output", output_path
    ]

    print(f"  [frontend-design] 실행: 책 #{number} - {title}")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            response = json.loads(result.stdout)
            return response
        else:
            print(f"  오류: {result.stderr}")
            return {"status": "error", "message": result.stderr}

    except subprocess.TimeoutExpired:
        return {"status": "error", "message": "타임아웃 (1분 초과)"}
    except json.JSONDecodeError:
        return {"status": "error", "message": f"JSON 파싱 오류: {result.stdout}"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def create_cover_image(celebrity, theme, output_path):
    """표지 이미지 생성 (nanobanana)"""
    title = f"{celebrity}이 추천하는 책 5권"

    return run_nanobanana([
        "cover",
        "--celebrity", celebrity,
        "--title", title,
        "--theme", theme,
        "--output", output_path
    ])


def create_book_image(number, book_title, author, summary, cover_url, theme, output_path):
    """책 소개 이미지 생성 (frontend-design)"""
    return run_frontend_design(
        number=number,
        title=book_title,
        author=author,
        summary=summary,
        cover_url=cover_url,
        output_path=output_path,
        theme=theme
    )


def create_cta_image(theme, output_path):
    """CTA 이미지 생성 (nanobanana)"""
    return run_nanobanana([
        "cta",
        "--main-text", "더 많은 책 추천이 궁금하다면",
        "--sub-text", "매주 새로운 도서 추천을 받아보세요",
        "--action", "팔로우하기",
        "--theme", theme,
        "--output", output_path
    ])


def save_post_history(celebrity, books, theme, images):
    """포스트 이력 저장"""
    print("\n이력 저장 중...")

    books_json = json.dumps(books, ensure_ascii=False)
    images_json = json.dumps(images, ensure_ascii=False)

    cmd = [
        sys.executable, HISTORY_SCRIPT, "save",
        "--celebrity", celebrity,
        "--books", books_json,
        "--theme", theme,
        "--images", images_json
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            response = json.loads(result.stdout)
            print(f"  이력 저장 완료 (ID: {response.get('post', {}).get('id', 'N/A')})")
            return response
        else:
            print(f"  이력 저장 실패: {result.stderr}")
            return {"status": "error", "message": result.stderr}

    except Exception as e:
        print(f"  이력 저장 오류: {str(e)}")
        return {"status": "error", "message": str(e)}


def main():
    print("=" * 60)
    print("Instagram Designer")
    print("  - 표지/CTA: nanobanana (Gemini API)")
    print("  - 책 소개: frontend-design (HTML/CSS)")
    print("=" * 60)

    # 도서 정보 로드
    book_info = load_book_info()

    if not book_info:
        print("book_info.json 파일을 찾을 수 없습니다.")
        return {"status": "error", "message": "book_info.json not found"}

    # 출력 디렉토리 생성
    output_dir = "/Users/jinyoon/Development/agent_test/output/instagram_posts"
    os.makedirs(output_dir, exist_ok=True)

    # 설정
    theme = "midnight_gold"
    books = book_info.get('books', [])[:5]

    # celebrity 추출
    celebrity = book_info.get('celebrity')
    if not celebrity and books:
        celebrity = books[0].get('recommended_by', '유명인')
    if not celebrity:
        celebrity = '유명인'

    print(f"\n유명인: {celebrity}")
    print(f"테마: {theme}")
    print(f"책 수: {len(books)}권")
    print(f"출력 디렉토리: {output_dir}")
    print()

    created_images = []
    failed_images = []

    # 1. 표지 이미지 생성 (nanobanana)
    print("[1/7] 표지 이미지 생성 중... (nanobanana)")
    cover_path = os.path.join(output_dir, "instagram_01_cover.png")
    result = create_cover_image(celebrity, theme, cover_path)

    if result.get("status") == "success":
        created_images.append(cover_path)
        print(f"  생성 완료: {cover_path}")
    else:
        failed_images.append(("cover", result.get("message", "알 수 없는 오류")))
        print(f"  실패: {result.get('message')}")

    # 2-6. 책 소개 이미지 생성 (frontend-design)
    # 알라딘 표지 이미지가 있는 책만 필터링
    valid_books = []
    for book in books:
        aladin = book.get('aladin', {})
        cover_url = aladin.get('coverLarge') or aladin.get('cover')
        if cover_url:
            valid_books.append(book)
        else:
            print(f"  ⚠️ '{book.get('title', 'Unknown')}' - 알라딘 표지 이미지 없음, 제외됨")

    if len(valid_books) < 5:
        print(f"\n⚠️ 경고: 알라딘 표지가 있는 책이 {len(valid_books)}권뿐입니다.")

    for idx, book in enumerate(valid_books[:5], 1):
        print(f"\n[{idx + 1}/7] 책 #{idx} 이미지 생성 중... (frontend-design)")

        book_title = book.get('title', f'책 {idx}')
        # 저자에서 번역자 정보 제거 (간결하게)
        author_full = book.get('author', '저자 미상')
        author = author_full.split(' (지은이)')[0] if ' (지은이)' in author_full else author_full

        # 알라딘 데이터에서 표지 URL 및 요약 추출
        aladin = book.get('aladin', {})
        cover_url = aladin.get('coverLarge') or aladin.get('cover')
        # cover200 → cover500 (고해상도)
        if cover_url and 'cover200' in cover_url:
            cover_url = cover_url.replace('cover200', 'cover500')
        summary = book.get('summary', f'{celebrity}가 추천한 책')

        print(f"  제목: {book_title}")
        print(f"  저자: {author}")
        print(f"  표지: {cover_url[:50]}..." if len(cover_url) > 50 else f"  표지: {cover_url}")

        output_path = os.path.join(output_dir, f"instagram_{idx + 1:02d}_book{idx}.png")
        result = create_book_image(idx, book_title, author, summary, cover_url, theme, output_path)

        if result.get("status") == "success":
            created_images.append(output_path)
            print(f"  생성 완료: {output_path}")
        else:
            failed_images.append((f"book{idx}", result.get("message", "알 수 없는 오류")))
            print(f"  실패: {result.get('message')}")

    # 7. CTA 이미지 생성 (nanobanana)
    print(f"\n[7/7] CTA 이미지 생성 중... (nanobanana)")
    cta_path = os.path.join(output_dir, "instagram_07_cta.png")
    result = create_cta_image(theme, cta_path)

    if result.get("status") == "success":
        created_images.append(cta_path)
        print(f"  생성 완료: {cta_path}")
    else:
        failed_images.append(("cta", result.get("message", "알 수 없는 오류")))
        print(f"  실패: {result.get('message')}")

    # 결과 요약
    print("\n" + "=" * 60)
    print("결과 요약")
    print("=" * 60)
    print(f"성공: {len(created_images)}개")
    print(f"실패: {len(failed_images)}개")

    if created_images:
        print(f"\n생성된 이미지:")
        for img in created_images:
            print(f"  - {img}")

    if failed_images:
        print(f"\n실패한 이미지:")
        for name, msg in failed_images:
            print(f"  - {name}: {msg}")

    # 이력 저장 (이미지가 하나라도 생성된 경우)
    if created_images:
        save_post_history(celebrity, books, theme, created_images)

    return {
        "status": "success" if len(created_images) == 7 else "partial",
        "celebrity": celebrity,
        "books_used": len(valid_books),
        "created_images": created_images,
        "failed_images": failed_images,
        "output_dir": output_dir
    }


if __name__ == "__main__":
    result = main()
    print(json.dumps(result, ensure_ascii=False, indent=2))
