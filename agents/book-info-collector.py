#!/usr/bin/env python3
"""
Book Info Collector Agent
알라딘 API를 통해 도서 상세 정보 수집
"""

import json
import os
import time
import urllib.request
import urllib.parse
from datetime import datetime

# 알라딘 API 키 (실제 사용 시 환경변수나 설정 파일에서 로드)
ALADIN_API_KEY = "ttbjinyoon1320001"  # 실제 API 키로 교체 필요

def load_korean_books():
    """korean_books.json 파일 로드"""
    input_file = "/Users/jinyoon/Development/agent_test/output/korean_books.json"

    if not os.path.exists(input_file):
        return None

    with open(input_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def search_aladin_book(title, author):
    """
    알라딘 API로 도서 검색
    """
    try:
        # API 파라미터 설정
        params = {
            'ttbkey': ALADIN_API_KEY,
            'Query': title,
            'QueryType': 'Title',
            'MaxResults': 1,
            'start': 1,
            'SearchTarget': 'Book',
            'output': 'js',
            'Version': '20131101'
        }

        url = 'http://www.aladin.co.kr/ttb/api/ItemSearch.aspx?' + urllib.parse.urlencode(params)

        # API 요청
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode('utf-8'))

            if data.get('item') and len(data['item']) > 0:
                item = data['item'][0]
                return {
                    'title': item.get('title', ''),
                    'author': item.get('author', ''),
                    'publisher': item.get('publisher', ''),
                    'pubDate': item.get('pubDate', ''),
                    'description': item.get('description', ''),
                    'isbn': item.get('isbn13', ''),
                    'cover': item.get('cover', ''),
                    'categoryName': item.get('categoryName', ''),
                    'priceStandard': item.get('priceStandard', 0),
                    'link': item.get('link', ''),
                    'found': True
                }

    except Exception as e:
        print(f"  ⚠️ API 오류: {title} - {str(e)}")

    # API 실패 시 기본 정보 반환
    return {
        'title': title,
        'author': author,
        'found': False
    }

def collect_book_info(korean_books_data):
    """
    각 도서의 상세 정보 수집
    """
    book_details = []

    for idx, book in enumerate(korean_books_data['korean_books'], 1):
        print(f"  [{idx}/{korean_books_data['korean_books_count']}] {book['title_ko']} 검색 중...")

        # 알라딘 API 검색
        aladin_info = search_aladin_book(book['title_ko'], book['author_ko'])

        # 기존 정보와 알라딘 정보 통합
        book_detail = {
            **book,
            'aladin': aladin_info,
            'collected_at': datetime.now().isoformat()
        }

        book_details.append(book_detail)

        # API 요청 제한 준수 (1초 대기)
        if idx < korean_books_data['korean_books_count']:
            time.sleep(1)

    return {
        "timestamp": datetime.now().isoformat(),
        "count": len(book_details),
        "books": book_details,
        "status": "success"
    }

def main():
    print("📖 알라딘에서 도서 정보를 수집합니다...")

    # 한국어 도서 데이터 로드
    korean_books_data = load_korean_books()

    if not korean_books_data:
        print("❌ korean_books.json 파일을 찾을 수 없습니다.")
        return {"status": "error"}

    if korean_books_data['korean_books_count'] < 5:
        print(f"⚠️ 최소 5권이 필요하지만 {korean_books_data['korean_books_count']}권만 있습니다.")

    # 도서 정보 수집
    result = collect_book_info(korean_books_data)

    # 결과 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/book_info.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\n✓ {result['count']}권의 도서 정보를 수집했습니다.")

    # 수집 성공률 표시
    found_count = sum(1 for book in result['books'] if book.get('aladin', {}).get('found', False))
    print(f"  - 알라딘 정보 수집 성공: {found_count}/{result['count']}권")

    print(f"\n결과 저장: {output_file}")
    return result

if __name__ == "__main__":
    main()
