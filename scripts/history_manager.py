#!/usr/bin/env python3
"""
이력 관리 스크립트

이미 생성한 celebrity-book 조합을 저장하고 조회합니다.
중복 추천을 방지하기 위해 사용됩니다.

사용법:
    # 이력 저장
    python history_manager.py save --celebrity "빌 게이츠" --books '[{"title_ko": "책1", "author_ko": "저자1"}, ...]'

    # 특정 유명인의 이력 조회
    python history_manager.py get --celebrity "빌 게이츠"

    # 전체 이력 조회
    python history_manager.py list

    # 특정 유명인의 추천된 책 목록만 조회 (중복 체크용)
    python history_manager.py get-books --celebrity "빌 게이츠"
"""

import os
import sys
import json
import argparse
from datetime import datetime

# 이력 파일 경로
HISTORY_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'post_history.json')


def ensure_history_file():
    """이력 파일이 없으면 생성"""
    history_path = os.path.normpath(HISTORY_FILE)
    history_dir = os.path.dirname(history_path)

    if not os.path.exists(history_dir):
        os.makedirs(history_dir)

    if not os.path.exists(history_path):
        with open(history_path, 'w', encoding='utf-8') as f:
            json.dump({"posts": []}, f, ensure_ascii=False, indent=2)

    return history_path


def load_history():
    """이력 파일 로드"""
    history_path = ensure_history_file()

    with open(history_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_history(data):
    """이력 파일 저장"""
    history_path = ensure_history_file()

    with open(history_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_post(celebrity: str, books: list, theme: str = None, images: list = None):
    """새로운 포스트 이력 추가"""
    history = load_history()

    # 책 정보 정리 (필요한 필드만 저장)
    books_simplified = []
    for book in books:
        books_simplified.append({
            "title": book.get('title', ''),
            "title_ko": book.get('title_ko', book.get('title', '')),
            "author": book.get('author', ''),
            "author_ko": book.get('author_ko', book.get('author', ''))
        })

    post = {
        "id": len(history['posts']) + 1,
        "celebrity": celebrity,
        "created_at": datetime.now().isoformat(),
        "books": books_simplified,
        "theme": theme or "midnight_gold",
        "image_count": len(images) if images else 7
    }

    history['posts'].append(post)
    save_history(history)

    return {
        "status": "success",
        "message": f"이력이 저장되었습니다. (ID: {post['id']})",
        "post": post
    }


def get_celebrity_history(celebrity: str):
    """특정 유명인의 포스트 이력 조회"""
    history = load_history()

    posts = [p for p in history['posts'] if p['celebrity'] == celebrity]

    return {
        "status": "success",
        "celebrity": celebrity,
        "post_count": len(posts),
        "posts": posts
    }


def get_recommended_books(celebrity: str):
    """특정 유명인에게 이미 추천된 책 목록 조회"""
    history = load_history()

    recommended_books = []
    for post in history['posts']:
        if post['celebrity'] == celebrity:
            for book in post.get('books', []):
                # 중복 제거
                book_key = (book.get('title_ko', ''), book.get('title', ''))
                if book_key not in [(b.get('title_ko', ''), b.get('title', '')) for b in recommended_books]:
                    recommended_books.append(book)

    return {
        "status": "success",
        "celebrity": celebrity,
        "book_count": len(recommended_books),
        "books": recommended_books
    }


def list_all_history():
    """전체 이력 조회"""
    history = load_history()

    # 유명인별 요약
    summary = {}
    for post in history['posts']:
        celeb = post['celebrity']
        if celeb not in summary:
            summary[celeb] = {
                "post_count": 0,
                "total_books": 0,
                "last_post": None
            }
        summary[celeb]['post_count'] += 1
        summary[celeb]['total_books'] += len(post.get('books', []))
        summary[celeb]['last_post'] = post['created_at']

    return {
        "status": "success",
        "total_posts": len(history['posts']),
        "celebrities": summary,
        "posts": history['posts']
    }


def main():
    parser = argparse.ArgumentParser(description='포스트 이력 관리')
    subparsers = parser.add_subparsers(dest='command', help='명령어')

    # save 명령
    save_parser = subparsers.add_parser('save', help='이력 저장')
    save_parser.add_argument('--celebrity', required=True, help='유명인 이름')
    save_parser.add_argument('--books', required=True, help='책 목록 (JSON)')
    save_parser.add_argument('--theme', help='색상 테마')
    save_parser.add_argument('--images', help='생성된 이미지 경로 (JSON)')

    # get 명령
    get_parser = subparsers.add_parser('get', help='특정 유명인 이력 조회')
    get_parser.add_argument('--celebrity', required=True, help='유명인 이름')

    # get-books 명령
    getbooks_parser = subparsers.add_parser('get-books', help='추천된 책 목록 조회')
    getbooks_parser.add_argument('--celebrity', required=True, help='유명인 이름')

    # list 명령
    subparsers.add_parser('list', help='전체 이력 조회')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == 'save':
        books = json.loads(args.books)
        images = json.loads(args.images) if args.images else None
        result = add_post(args.celebrity, books, args.theme, images)

    elif args.command == 'get':
        result = get_celebrity_history(args.celebrity)

    elif args.command == 'get-books':
        result = get_recommended_books(args.celebrity)

    elif args.command == 'list':
        result = list_all_history()

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
