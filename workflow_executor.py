#!/usr/bin/env python3
"""
Direct Workflow Executor
각 에이전트를 직접 import하여 실행
"""

import sys
import os

# 프로젝트 경로 추가
sys.path.insert(0, '/Users/jinyoon/Development/agent_test/agents')

def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     Instagram Book Post Workflow                         ║
║     도서 추천 인스타그램 포스트 생성                      ║
╚══════════════════════════════════════════════════════════╝
    """)

    try:
        # 1단계: Celebrity Finder
        print("\n[단계 1/5] 이번 주 화제의 유명인사 찾기")
        print("="*60)
        exec(open('/Users/jinyoon/Development/agent_test/agents/celebrity-finder.py').read())

        # 2단계: Book Finder
        print("\n[단계 2/5] 추천 도서 찾기")
        print("="*60)
        exec(open('/Users/jinyoon/Development/agent_test/agents/book-finder.py').read())

        # 3단계: Korean Checker
        print("\n[단계 3/5] 한국어 번역본 확인")
        print("="*60)
        exec(open('/Users/jinyoon/Development/agent_test/agents/korean-checker.py').read())

        # 4단계: Book Info Collector
        print("\n[단계 4/5] 알라딘 도서 정보 수집")
        print("="*60)
        exec(open('/Users/jinyoon/Development/agent_test/agents/book-info-collector.py').read())

        # 5단계: Instagram Designer
        print("\n[단계 5/5] 인스타그램 이미지 생성")
        print("="*60)
        exec(open('/Users/jinyoon/Development/agent_test/agents/instagram-designer.py').read())

        print("\n" + "="*60)
        print("✓ 전체 워크플로우 완료!")
        print("="*60)

        # 최종 결과 표시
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
            print(f"  - {book['title_ko']} ({book['author_ko']})")
            print(f"    추천: {book['recommended_by']}")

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
