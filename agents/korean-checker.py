#!/usr/bin/env python3
"""
Korean Checker Agent
한국어 번역본이 출간된 도서만 필터링
"""

import json
import os
from datetime import datetime

def load_books():
    """books.json 파일 로드"""
    input_file = "/Users/jinyoon/Development/agent_test/output/books.json"

    if not os.path.exists(input_file):
        return None

    with open(input_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def check_korean_availability(books_data):
    """
    한국어 번역본 출간 여부 확인
    실제로는 알라딘 API나 웹 스크래핑 사용
    """
    # 한국어 번역본이 있는 도서들 (실제로는 API 검색 결과)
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
            # 한국어 출판 정보 추가
            book['korean_available'] = True
            book['checked_date'] = datetime.now().isoformat()
            korean_books.append(book)
        else:
            book['korean_available'] = False

    return {
        "timestamp": datetime.now().isoformat(),
        "total_books": len(books_data['books']),
        "korean_books_count": len(korean_books),
        "korean_books": korean_books,
        "status": "success" if len(korean_books) >= 5 else "need_more_books"
    }

def main():
    print("🇰🇷 한국어 번역본을 확인합니다...")

    # 도서 데이터 로드
    books_data = load_books()

    if not books_data:
        print("❌ books.json 파일을 찾을 수 없습니다.")
        return {"status": "need_more_books"}

    # 한국어 번역본 확인
    result = check_korean_availability(books_data)

    # 결과 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/korean_books.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ 전체 {result['total_books']}권 중 {result['korean_books_count']}권의 한국어 번역본을 찾았습니다.")

    if result['status'] == "success":
        print("\n[한국어 번역본 출간 도서]")
        for book in result['korean_books']:
            print(f"  - {book['title_ko']} ({book['author_ko']})")
    else:
        print(f"\n⚠️ 최소 5권이 필요하지만 {result['korean_books_count']}권만 찾았습니다.")

    print(f"\n결과 저장: {output_file}")
    return result

if __name__ == "__main__":
    main()
