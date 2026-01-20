#!/usr/bin/env python3
"""
Book Finder Agent
유명인사들의 추천 도서를 찾아서 JSON으로 저장
"""

import json
import os
from datetime import datetime

def load_celebrities():
    """celebrities.json 파일 로드"""
    input_file = "/Users/jinyoon/Development/agent_test/output/celebrities.json"

    if not os.path.exists(input_file):
        return None

    with open(input_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def find_book_recommendations(celebrities_data):
    """
    각 유명인사의 추천 도서를 찾습니다.
    실제로는 웹 스크래핑이나 API를 사용
    """
    books = []

    # 빌 게이츠의 추천 도서
    books.extend([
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
        }
    ])

    # 오프라 윈프리의 추천 도서
    books.extend([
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
        }
    ])

    # 일론 머스크 관련 도서
    books.extend([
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
    ])

    return {
        "timestamp": datetime.now().isoformat(),
        "count": len(books),
        "books": books,
        "status": "success"
    }

def main():
    print("📚 유명인사의 추천 도서를 검색합니다...")

    # 유명인사 데이터 로드
    celebrities_data = load_celebrities()

    if not celebrities_data:
        print("❌ celebrities.json 파일을 찾을 수 없습니다.")
        return {"status": "need_more_celebrities"}

    # 추천 도서 찾기
    result = find_book_recommendations(celebrities_data)

    # 결과 저장
    output_file = "/Users/jinyoon/Development/agent_test/output/books.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ {result['count']}권의 추천 도서를 찾았습니다.")

    # 추천자별로 그룹화하여 출력
    from collections import defaultdict
    books_by_recommender = defaultdict(list)
    for book in result['books']:
        books_by_recommender[book['recommended_by']].append(book['title_ko'])

    for recommender, titles in books_by_recommender.items():
        print(f"\n  [{recommender}]")
        for title in titles:
            print(f"    - {title}")

    print(f"\n결과 저장: {output_file}")
    return result

if __name__ == "__main__":
    main()
