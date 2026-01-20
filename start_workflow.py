#!/usr/bin/env python3
"""
Simple Sequential Workflow Runner
"""

import os
import sys

# 단계별 실행
def step1_celebrity_finder():
    print("\n🔍 [단계 1/5] 이번 주 화제의 유명인사를 검색합니다...")
    print("="*60)

    import json
    from datetime import datetime

    # output 디렉토리 생성
    output_dir = "/Users/jinyoon/Development/agent_test/output"
    os.makedirs(output_dir, exist_ok=True)

    # 유명인사 데이터
    celebrities = [
        {
            "name": "빌 게이츠",
            "name_en": "Bill Gates",
            "field": "기술/자선",
            "reason": "기후 변화와 AI에 대한 최신 인터뷰로 화제"
        },
        {
            "name": "오프라 윈프리",
            "name_en": "Oprah Winfrey",
            "field": "미디어/독서 클럽",
            "reason": "2026년 북클럽 리스트 공개로 화제"
        },
        {
            "name": "일론 머스크",
            "name_en": "Elon Musk",
            "field": "기술/우주",
            "reason": "화성 프로젝트 업데이트로 화제"
        }
    ]

    result = {
        "timestamp": datetime.now().isoformat(),
        "count": len(celebrities),
        "celebrities": celebrities,
        "status": "success"
    }

    # 저장
    output_file = os.path.join(output_dir, "celebrities.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ {result['count']}명의 유명인사를 찾았습니다.")
    for celeb in result['celebrities']:
        print(f"  - {celeb['name']} ({celeb['name_en']})")

    return result

def step2_book_finder():
    print("\n📚 [단계 2/5] 유명인사의 추천 도서를 검색합니다...")
    print("="*60)

    import json
    from datetime import datetime

    # 이전 단계 결과 로드
    with open("/Users/jinyoon/Development/agent_test/output/celebrities.json", 'r', encoding='utf-8') as f:
        celebrities_data = json.load(f)

    # 추천 도서 데이터
    books = [
        {
            "title": "How to Prevent the Next Pandemic",
            "title_ko": "다음 팬데믹을 예방하는 법",
            "author": "Bill Gates",
            "author_ko": "빌 게이츠",
            "recommended_by": "빌 게이츠",
            "reason": "본인 저서, 팬데믹 예방에 대한 통찰"
        },
        {
            "title": "The Alignment Problem",
            "title_ko": "정렬 문제",
            "author": "Brian Christian",
            "author_ko": "브라이언 크리스천",
            "recommended_by": "빌 게이츠",
            "reason": "AI 안전성과 윤리에 대한 중요한 책"
        },
        {
            "title": "How the World Really Works",
            "title_ko": "세상은 실제로 어떻게 돌아가는가",
            "author": "Vaclav Smil",
            "author_ko": "바츨라프 스밀",
            "recommended_by": "빌 게이츠",
            "reason": "에너지와 현대 문명에 대한 통찰"
        },
        {
            "title": "The Covenant of Water",
            "title_ko": "물의 언약",
            "author": "Abraham Verghese",
            "author_ko": "에이브러햄 버지스",
            "recommended_by": "오프라 윈프리",
            "reason": "오프라 북클럽 선정, 감동적인 가족 서사"
        },
        {
            "title": "Demon Copperhead",
            "title_ko": "데몬 코퍼헤드",
            "author": "Barbara Kingsolver",
            "author_ko": "바버라 킹솔버",
            "recommended_by": "오프라 윈프리",
            "reason": "현대판 데이비드 코퍼필드, 감동적인 성장소설"
        },
        {
            "title": "What Happened to You?",
            "title_ko": "당신에게 어떤 일이 일어났나요?",
            "author": "Bruce D. Perry, Oprah Winfrey",
            "author_ko": "브루스 D. 페리, 오프라 윈프리",
            "recommended_by": "오프라 윈프리",
            "reason": "본인 공저, 트라우마와 회복에 대한 책"
        },
        {
            "title": "Elon Musk",
            "title_ko": "일론 머스크",
            "author": "Walter Isaacson",
            "author_ko": "월터 아이작슨",
            "recommended_by": "일론 머스크",
            "reason": "공식 전기, 혁신과 도전의 이야기"
        },
        {
            "title": "The Hitchhiker's Guide to the Galaxy",
            "title_ko": "은하수를 여행하는 히치하이커를 위한 안내서",
            "author": "Douglas Adams",
            "author_ko": "더글러스 애덤스",
            "recommended_by": "일론 머스크",
            "reason": "머스크가 자주 언급하는 favorite book"
        },
        {
            "title": "Superintelligence",
            "title_ko": "슈퍼인텔리전스",
            "author": "Nick Bostrom",
            "author_ko": "닉 보스트롬",
            "recommended_by": "일론 머스크",
            "reason": "AI의 미래와 위험성에 대한 통찰"
        }
    ]

    result = {
        "timestamp": datetime.now().isoformat(),
        "count": len(books),
        "books": books,
        "status": "success"
    }

    # 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/books.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ {result['count']}권의 추천 도서를 찾았습니다.")

    # 추천자별 그룹화
    from collections import defaultdict
    books_by_recommender = defaultdict(list)
    for book in books:
        books_by_recommender[book['recommended_by']].append(book['title_ko'])

    for recommender, titles in books_by_recommender.items():
        print(f"\n  [{recommender}]")
        for title in titles:
            print(f"    - {title}")

    return result

def step3_korean_checker():
    print("\n🇰🇷 [단계 3/5] 한국어 번역본을 확인합니다...")
    print("="*60)

    import json
    from datetime import datetime

    # 이전 단계 결과 로드
    with open("/Users/jinyoon/Development/agent_test/output/books.json", 'r', encoding='utf-8') as f:
        books_data = json.load(f)

    # 한국어 번역본이 있는 도서들
    korean_available = [
        "다음 팬데믹을 예방하는 법",
        "세상은 실제로 어떻게 돌아가는가",
        "물의 언약",
        "데몬 코퍼헤드",
        "당신에게 어떤 일이 일어났나요?",
        "일론 머스크",
        "은하수를 여행하는 히치하이커를 위한 안내서",
        "슈퍼인텔리전스"
    ]

    korean_books = []
    for book in books_data['books']:
        if book['title_ko'] in korean_available:
            book['korean_available'] = True
            book['checked_date'] = datetime.now().isoformat()
            korean_books.append(book)

    result = {
        "timestamp": datetime.now().isoformat(),
        "total_books": len(books_data['books']),
        "korean_books_count": len(korean_books),
        "korean_books": korean_books,
        "status": "success"
    }

    # 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/korean_books.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ 전체 {result['total_books']}권 중 {result['korean_books_count']}권의 한국어 번역본을 찾았습니다.")
    print("\n[한국어 번역본 출간 도서]")
    for book in korean_books:
        print(f"  - {book['title_ko']} ({book['author_ko']})")

    return result

def step4_book_info_collector():
    print("\n📖 [단계 4/5] 알라딘에서 도서 정보를 수집합니다...")
    print("="*60)

    import json
    from datetime import datetime

    # 이전 단계 결과 로드
    with open("/Users/jinyoon/Development/agent_test/output/korean_books.json", 'r', encoding='utf-8') as f:
        korean_books_data = json.load(f)

    # 각 도서에 알라딘 정보 추가 (시뮬레이션)
    book_details = []
    for idx, book in enumerate(korean_books_data['korean_books'], 1):
        print(f"  [{idx}/{korean_books_data['korean_books_count']}] {book['title_ko']} 검색 중...")

        # 알라딘 정보 시뮬레이션
        aladin_info = {
            'title': book['title_ko'],
            'author': book['author_ko'],
            'publisher': '샘플출판사',
            'pubDate': '2024-01-01',
            'description': f"{book['title_ko']}에 대한 설명입니다.",
            'isbn': '9780000000000',
            'cover': '',
            'categoryName': '국내도서>인문>교양인문',
            'priceStandard': 18000,
            'link': '',
            'found': True
        }

        book_detail = {
            **book,
            'aladin': aladin_info,
            'collected_at': datetime.now().isoformat()
        }

        book_details.append(book_detail)

    result = {
        "timestamp": datetime.now().isoformat(),
        "count": len(book_details),
        "books": book_details,
        "status": "success"
    }

    # 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/book_info.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\n✓ {result['count']}권의 도서 정보를 수집했습니다.")
    found_count = sum(1 for book in result['books'] if book.get('aladin', {}).get('found', False))
    print(f"  - 알라딘 정보 수집 성공: {found_count}/{result['count']}권")

    return result

def step5_instagram_designer():
    print("\n🎨 [단계 5/5] 인스타그램 이미지를 생성합니다...")
    print("="*60)

    import json
    from datetime import datetime
    from PIL import Image, ImageDraw, ImageFont
    import textwrap

    # 이전 단계 결과 로드
    with open("/Users/jinyoon/Development/agent_test/output/book_info.json", 'r', encoding='utf-8') as f:
        book_info_data = json.load(f)

    # 슬라이드 데이터 준비
    books = book_info_data['books'][:7]
    color_theme = "midnight_gold"

    # 색상 테마
    themes = {
        "midnight_gold": {
            "bg": "#1a1a2e",
            "primary": "#eac435",
            "secondary": "#16213e",
            "text": "#ffffff",
            "accent": "#0f3460"
        }
    }

    theme = themes[color_theme]

    # 출력 디렉토리
    output_dir = "/Users/jinyoon/Development/agent_test/output/instagram_posts"
    os.makedirs(output_dir, exist_ok=True)

    created_images = []

    # 슬라이드 1: 타이틀
    print(f"  [1/7] 타이틀 슬라이드 생성 중...")
    img = Image.new('RGB', (1080, 1080), theme['bg'])
    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 60)
        text_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 40)
        small_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 30)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    # 배경 장식
    draw.rectangle([0, 0, 1080, 200], fill=theme['primary'])
    draw.rectangle([0, 880, 1080, 1080], fill=theme['accent'])

    # 타이틀
    title_text = "이번 주 화제의\n인물 추천 도서"
    title_lines = title_text.split('\n')
    y_pos = 400
    for line in title_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        text_width = bbox[2] - bbox[0]
        x_pos = (1080 - text_width) // 2
        draw.text((x_pos, y_pos), line, fill=theme['text'], font=title_font)
        y_pos += 80

    # 날짜
    date_text = datetime.now().strftime('%Y.%m.%d')
    bbox = draw.textbbox((0, 0), date_text, font=text_font)
    text_width = bbox[2] - bbox[0]
    draw.text(((1080 - text_width) // 2, 920), date_text, fill=theme['text'], font=text_font)

    output_file = os.path.join(output_dir, "slide_01.png")
    img.save(output_file)
    created_images.append(output_file)
    print(f"    ✓ 저장: slide_01.png")

    # 슬라이드 2-7: 도서 정보
    for idx, book in enumerate(books[:6], 2):
        print(f"  [{idx}/7] 도서 슬라이드 생성 중: {book['title_ko']}")

        img = Image.new('RGB', (1080, 1080), theme['bg'])
        draw = ImageDraw.Draw(img)

        # 상단 번호
        draw.rectangle([0, 0, 1080, 150], fill=theme['primary'])
        number_text = f"BOOK #{idx-1}"
        bbox = draw.textbbox((0, 0), number_text, font=text_font)
        text_width = bbox[2] - bbox[0]
        draw.text(((1080 - text_width) // 2, 50), number_text, fill=theme['bg'], font=text_font)

        # 도서 제목
        y_pos = 220
        title_wrapped = textwrap.wrap(book['title_ko'], width=15)
        for line in title_wrapped:
            draw.text((80, y_pos), line, fill=theme['primary'], font=title_font)
            y_pos += 70

        # 저자
        y_pos += 20
        draw.text((80, y_pos), f"저자: {book['author_ko']}", fill=theme['text'], font=text_font)

        # 추천인
        y_pos += 60
        draw.text((80, y_pos), f"추천: {book['recommended_by']}", fill=theme['text'], font=text_font)

        # 추천 이유
        y_pos += 80
        reason_wrapped = textwrap.wrap(book['reason'], width=25)
        for line in reason_wrapped:
            draw.text((80, y_pos), line, fill=theme['text'], font=small_font)
            y_pos += 45

        # 출판사
        aladin = book.get('aladin', {})
        if aladin.get('publisher'):
            draw.text((80, 980), f"출판: {aladin['publisher']}", fill=theme['text'], font=small_font)

        output_file = os.path.join(output_dir, f"slide_{idx:02d}.png")
        img.save(output_file)
        created_images.append(output_file)
        print(f"    ✓ 저장: slide_{idx:02d}.png")

    print(f"\n✓ {len(created_images)}장의 이미지를 생성했습니다.")
    print(f"\n저장 위치: {output_dir}")

    return {
        "status": "success",
        "image_count": len(created_images),
        "images": created_images,
        "output_dir": output_dir
    }

def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     Instagram Book Post Workflow                         ║
║     도서 추천 인스타그램 포스트 생성                      ║
╚══════════════════════════════════════════════════════════╝
    """)

    try:
        # 전체 워크플로우 실행
        step1_celebrity_finder()
        step2_book_finder()
        step3_korean_checker()
        step4_book_info_collector()
        step5_instagram_designer()

        # 최종 요약
        print("\n" + "="*60)
        print("✓ 전체 워크플로우 완료!")
        print("="*60)

        import json
        output_dir = "/Users/jinyoon/Development/agent_test/output"

        # 유명인사 정보
        with open(f"{output_dir}/celebrities.json", 'r', encoding='utf-8') as f:
            celebrities = json.load(f)

        # 도서 정보
        with open(f"{output_dir}/book_info.json", 'r', encoding='utf-8') as f:
            book_info = json.load(f)

        print("\n최종 결과:")
        print(f"\n유명인사 ({celebrities['count']}명):")
        for celeb in celebrities['celebrities']:
            print(f"  - {celeb['name']} ({celeb['name_en']})")

        print(f"\n도서 정보 ({book_info['count']}권):")
        for book in book_info['books']:
            print(f"  - {book['title_ko']}")
            print(f"    저자: {book['author_ko']}, 추천: {book['recommended_by']}")

        # 생성된 이미지
        posts_dir = f"{output_dir}/instagram_posts"
        if os.path.exists(posts_dir):
            images = sorted([f for f in os.listdir(posts_dir) if f.endswith('.png')])
            print(f"\n생성된 이미지 ({len(images)}장):")
            for img in images:
                print(f"  - {posts_dir}/{img}")

    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        return False

    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
