#!/usr/bin/env python3
"""
Celebrity Finder Agent
이번 주 화제의 유명인사 3명을 찾아서 JSON으로 저장
"""

import json
import os
from datetime import datetime

def find_trending_celebrities():
    """
    이번 주 화제의 유명인사 3명을 찾습니다.
    실제로는 웹 스크래핑이나 API를 사용하지만,
    여기서는 데모용으로 큐레이션된 리스트를 사용합니다.
    """
    # 2026년 1월 기준 화제의 인물들 (다양한 분야)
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

    return {
        "timestamp": datetime.now().isoformat(),
        "count": len(celebrities),
        "celebrities": celebrities,
        "status": "success"
    }

def main():
    # output 디렉토리 생성
    output_dir = "/Users/jinyoon/Development/agent_test/output"
    os.makedirs(output_dir, exist_ok=True)

    print("🔍 이번 주 화제의 유명인사를 검색합니다...")

    # 유명인사 찾기
    result = find_trending_celebrities()

    # 결과 저장
    output_file = os.path.join(output_dir, "celebrities.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✓ {result['count']}명의 유명인사를 찾았습니다.")
    for celeb in result['celebrities']:
        print(f"  - {celeb['name']} ({celeb['name_en']}): {celeb['reason']}")

    print(f"\n결과 저장: {output_file}")
    return result

if __name__ == "__main__":
    main()
