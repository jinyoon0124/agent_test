#!/usr/bin/env python3
"""
Instagram Book Post Workflow Orchestrator
전체 워크플로우를 순차적으로 실행
"""

import subprocess
import sys
import os
import json

# Python 실행 경로
PYTHON_PATH = "/Applications/Xcode.app/Contents/Developer/usr/bin/python3"

def run_agent(agent_name, agent_script):
    """에이전트 실행"""
    print(f"\n{'='*60}")
    print(f"Running: {agent_name}")
    print(f"{'='*60}\n")

    try:
        result = subprocess.run(
            [PYTHON_PATH, agent_script],
            cwd="/Users/jinyoon/Development/agent_test",
            capture_output=True,
            text=True,
            timeout=60
        )

        print(result.stdout)

        if result.stderr:
            print(f"Errors/Warnings:\n{result.stderr}")

        if result.returncode != 0:
            print(f"❌ {agent_name} failed with return code {result.returncode}")
            return False

        return True

    except subprocess.TimeoutExpired:
        print(f"❌ {agent_name} timed out")
        return False
    except Exception as e:
        print(f"❌ {agent_name} error: {e}")
        return False

def check_output_file(filepath, min_count=None):
    """출력 파일 확인"""
    if not os.path.exists(filepath):
        print(f"❌ 파일을 찾을 수 없습니다: {filepath}")
        return False

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if min_count and 'count' in data:
            if data['count'] < min_count:
                print(f"⚠️ 최소 {min_count}개 필요하지만 {data['count']}개만 있습니다.")
                return False

        print(f"✓ 파일 확인 완료: {filepath}")
        return True

    except Exception as e:
        print(f"❌ 파일 확인 오류: {e}")
        return False

def main():
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║     Instagram Book Post Workflow                         ║
    ║     도서 추천 인스타그램 포스트 생성                      ║
    ╚══════════════════════════════════════════════════════════╝
    """)

    agents_dir = "/Users/jinyoon/Development/agent_test/agents"
    output_dir = "/Users/jinyoon/Development/agent_test/output"

    # output 디렉토리 생성
    os.makedirs(output_dir, exist_ok=True)

    # 1단계: Celebrity Finder
    step = 1
    max_retries = 3

    print(f"\n[단계 {step}/5] 이번 주 화제의 유명인사 찾기")
    for attempt in range(1, max_retries + 1):
        if attempt > 1:
            print(f"\n재시도 {attempt}/{max_retries}...")

        if run_agent("celebrity-finder", f"{agents_dir}/celebrity-finder.py"):
            if check_output_file(f"{output_dir}/celebrities.json", min_count=3):
                break
        else:
            if attempt == max_retries:
                print(f"\n❌ 단계 {step} 실패")
                return False

    # 2단계: Book Finder
    step = 2
    print(f"\n[단계 {step}/5] 추천 도서 찾기")
    for attempt in range(1, max_retries + 1):
        if attempt > 1:
            print(f"\n재시도 {attempt}/{max_retries}...")

        if run_agent("book-finder", f"{agents_dir}/book-finder.py"):
            if check_output_file(f"{output_dir}/books.json"):
                break
        else:
            if attempt == max_retries:
                print(f"\n❌ 단계 {step} 실패")
                return False

    # 3단계: Korean Checker
    step = 3
    print(f"\n[단계 {step}/5] 한국어 번역본 확인")
    for attempt in range(1, max_retries + 1):
        if attempt > 1:
            print(f"\n재시도 {attempt}/{max_retries}...")

        if run_agent("korean-checker", f"{agents_dir}/korean-checker.py"):
            if check_output_file(f"{output_dir}/korean_books.json", min_count=5):
                break
        else:
            if attempt == max_retries:
                print(f"\n❌ 단계 {step} 실패")
                return False

    # 4단계: Book Info Collector
    step = 4
    print(f"\n[단계 {step}/5] 알라딘 도서 정보 수집")
    for attempt in range(1, max_retries + 1):
        if attempt > 1:
            print(f"\n재시도 {attempt}/{max_retries}...")

        if run_agent("book-info-collector", f"{agents_dir}/book-info-collector.py"):
            if check_output_file(f"{output_dir}/book_info.json", min_count=5):
                break
        else:
            if attempt == max_retries:
                print(f"\n❌ 단계 {step} 실패")
                return False

    # 5단계: Instagram Designer
    step = 5
    print(f"\n[단계 {step}/5] 인스타그램 이미지 생성")
    for attempt in range(1, max_retries + 1):
        if attempt > 1:
            print(f"\n재시도 {attempt}/{max_retries}...")

        if run_agent("instagram-designer", f"{agents_dir}/instagram-designer.py"):
            # 생성된 이미지 확인
            posts_dir = f"{output_dir}/instagram_posts"
            if os.path.exists(posts_dir):
                images = [f for f in os.listdir(posts_dir) if f.endswith('.png')]
                if len(images) > 0:
                    print(f"\n✓ {len(images)}장의 이미지가 생성되었습니다.")
                    break
        else:
            if attempt == max_retries:
                print(f"\n❌ 단계 {step} 실패")
                return False

    # 완료
    print(f"\n{'='*60}")
    print("✓ 전체 워크플로우 완료!")
    print(f"{'='*60}\n")

    # 결과 요약
    print("생성된 파일:")
    print(f"  - {output_dir}/celebrities.json")
    print(f"  - {output_dir}/books.json")
    print(f"  - {output_dir}/korean_books.json")
    print(f"  - {output_dir}/book_info.json")
    print(f"  - {output_dir}/instagram_posts/ (이미지 파일들)")

    # 최종 통계
    try:
        with open(f"{output_dir}/book_info.json", 'r', encoding='utf-8') as f:
            book_info = json.load(f)

        print(f"\n최종 통계:")
        print(f"  - 유명인사: 3명")
        print(f"  - 수집된 도서: {book_info['count']}권")

        posts_dir = f"{output_dir}/instagram_posts"
        if os.path.exists(posts_dir):
            images = [f for f in os.listdir(posts_dir) if f.endswith('.png')]
            print(f"  - 생성된 이미지: {len(images)}장")

    except:
        pass

    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
