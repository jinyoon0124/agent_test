#!/usr/bin/env python3
"""
Book Info Collector Agent
알라딘 API를 통해 도서 상세 정보 수집
Gemini API로 책 설명 요약 생성
"""

import json
import os
import time
import urllib.request
import urllib.parse
from datetime import datetime

# 알라딘 API 키
ALADIN_API_KEY = "ttbdragonjh882315001"

# Gemini API 설정
try:
    from google import genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


def load_gemini_api_key():
    """config/secrets.json에서 Gemini API 키 로드"""
    # 1. 환경변수 확인
    api_key = os.environ.get('GEMINI_API_KEY')
    if api_key:
        return api_key

    # 2. config/secrets.json 파일 확인
    config_path = "/Users/jinyoon/Development/agent_test/config/secrets.json"
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
                if 'GEMINI_API_KEY' in config:
                    return config['GEMINI_API_KEY']
        except:
            pass
    return None


def summarize_book_description(title, author, description):
    """Gemini API로 책 설명을 한두 문장으로 요약"""
    if not GEMINI_AVAILABLE:
        return None

    api_key = load_gemini_api_key()
    if not api_key:
        return None

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""다음 책의 설명을 읽고, 인스타그램 포스트용 한 문장 요약을 작성하세요.

규칙:
- 반드시 40자 이내
- 한 문장으로 작성
- 해시태그, 이모지, 책 제목 포함 금지
- 책의 핵심 내용만 담기

책 제목: {title}
저자: {author}
설명: {description}

요약:"""

        response = client.models.generate_content(
            model='gemini-2.0-flash-exp',
            contents=prompt
        )

        summary = response.text.strip()
        # 불필요한 접두사 제거
        if summary.startswith('요약:'):
            summary = summary[3:].strip()
        return summary

    except Exception as e:
        print(f"    ⚠️ 요약 생성 실패: {str(e)}")
        return None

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
                # 고화질 이미지 URL로 변환 (coversum -> cover500)
                cover_url = item.get('cover', '')
                if cover_url:
                    cover_url = cover_url.replace('coversum', 'cover500')
                return {
                    'title': item.get('title', ''),
                    'author': item.get('author', ''),
                    'publisher': item.get('publisher', ''),
                    'pubDate': item.get('pubDate', ''),
                    'description': item.get('description', ''),
                    'isbn': item.get('isbn13', ''),
                    'cover': cover_url,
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

    # 대체 검색어 매핑 (한국어 제목으로 검색 실패 시 사용)
    alt_search_map = {
        '작은 불씨들': 'Little Fires Everywhere',
        '그가 내게 남긴 마지막 것': '로라 데이브',
    }

    total_count = korean_books_data.get('korean_books_count') or korean_books_data.get('count', len(korean_books_data['korean_books']))
    for idx, book in enumerate(korean_books_data['korean_books'], 1):
        print(f"  [{idx}/{total_count}] {book['title_ko']} 검색 중...")

        # 알라딘 API 검색
        aladin_info = search_aladin_book(book['title_ko'], book['author_ko'])

        # 검색 실패 시 대체 검색어로 재시도
        if not aladin_info.get('found') and book['title_ko'] in alt_search_map:
            alt_query = alt_search_map[book['title_ko']]
            print(f"    → 대체 검색어로 재시도: {alt_query}")
            aladin_info = search_aladin_book(alt_query, book['author_ko'])
            time.sleep(1)

        # 알라딘 설명을 바탕으로 요약 생성
        summary = None
        if aladin_info.get('found') and aladin_info.get('description'):
            print(f"    → 요약 생성 중...")
            summary = summarize_book_description(
                book['title_ko'],
                book['author_ko'],
                aladin_info['description']
            )
            if summary:
                print(f"    ✓ 요약: {summary[:40]}...")

        # 기존 정보와 알라딘 정보 통합
        book_detail = {
            **book,
            'aladin': aladin_info,
            'summary': summary,  # AI 생성 요약
            'collected_at': datetime.now().isoformat()
        }

        book_details.append(book_detail)

        # API 요청 제한 준수 (1초 대기)
        if idx < total_count:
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

    book_count = korean_books_data.get('korean_books_count') or korean_books_data.get('count', 0)
    if book_count < 5:
        print(f"⚠️ 최소 5권이 필요하지만 {book_count}권만 있습니다.")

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
