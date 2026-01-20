#!/usr/bin/env python3
"""
알라딘 Open API를 사용하여 도서를 검색하는 스크립트

사용법:
    python aladin_search.py "책 제목"

API 키 설정:
    config/secrets.json 파일에 ALADIN_TTB_KEY 설정
    또는 ALADIN_TTB_KEY 환경변수 설정

출력:
    JSON 형식의 도서 정보

Exit codes:
    0: 성공
    1: 검색 결과 없음
    2: API 오류
"""

import os
import sys
import json
import urllib.request
import urllib.parse
import urllib.error


def load_api_key(key_name: str) -> str:
    """config/secrets.json 또는 환경변수에서 API 키 로드"""
    # 1. 환경변수 확인
    api_key = os.environ.get(key_name)
    if api_key:
        return api_key

    # 2. config/secrets.json 파일 확인
    config_paths = [
        os.path.join(os.path.dirname(__file__), '..', 'config', 'secrets.json'),
        os.path.join(os.getcwd(), 'config', 'secrets.json'),
        'config/secrets.json'
    ]

    for config_path in config_paths:
        config_path = os.path.normpath(config_path)
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    if key_name in config and config[key_name]:
                        return config[key_name]
            except (json.JSONDecodeError, IOError):
                continue

    return None


def search_book(query: str) -> dict:
    """알라딘 API로 도서 검색"""

    # API 키 확인
    ttb_key = load_api_key('ALADIN_TTB_KEY')
    if not ttb_key:
        return {
            "status": "error",
            "code": "NO_API_KEY",
            "message": "ALADIN_TTB_KEY가 설정되지 않았습니다. config/secrets.json 파일에 설정하거나 환경변수를 설정해주세요."
        }

    # API 요청 URL 구성
    base_url = "http://www.aladin.co.kr/ttb/api/ItemSearch.aspx"
    params = {
        "ttbkey": ttb_key,
        "Query": query,
        "QueryType": "Title",
        "MaxResults": 1,
        "start": 1,
        "SearchTarget": "Book",
        "output": "js",
        "Version": "20131101",
        "Cover": "Big"
    }

    url = f"{base_url}?{urllib.parse.urlencode(params)}"

    try:
        # API 요청
        with urllib.request.urlopen(url, timeout=10) as response:
            data = response.read().decode('utf-8')

            # JSON 파싱 (알라딘 API는 JSONP 형태로 반환할 수 있음)
            # 순수 JSON으로 반환되도록 output=js 사용
            result = json.loads(data)

            # 검색 결과 확인
            if result.get('totalResults', 0) == 0:
                return {
                    "status": "error",
                    "code": "NOT_FOUND",
                    "message": f"'{query}'에 대한 검색 결과가 없습니다."
                }

            # 첫 번째 결과 추출
            item = result['item'][0]

            # 대형 표지 이미지 URL 생성
            cover_url = item.get('cover', '')
            cover_large_url = cover_url.replace('cover/', 'cover500/') if cover_url else ''

            return {
                "status": "success",
                "book": {
                    "title": item.get('title', ''),
                    "author": item.get('author', ''),
                    "publisher": item.get('publisher', ''),
                    "pubDate": item.get('pubDate', ''),
                    "cover": cover_url,
                    "coverLarge": cover_large_url,
                    "description": item.get('description', ''),
                    "isbn": item.get('isbn', ''),
                    "isbn13": item.get('isbn13', ''),
                    "priceStandard": item.get('priceStandard', 0),
                    "link": item.get('link', '')
                }
            }

    except urllib.error.URLError as e:
        return {
            "status": "error",
            "code": "NETWORK_ERROR",
            "message": f"네트워크 오류: {str(e)}"
        }
    except json.JSONDecodeError as e:
        return {
            "status": "error",
            "code": "PARSE_ERROR",
            "message": f"응답 파싱 오류: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "code": "UNKNOWN_ERROR",
            "message": f"알 수 없는 오류: {str(e)}"
        }


def main():
    # 인자 확인
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "code": "INVALID_ARGS",
            "message": "사용법: python aladin_search.py \"책 제목\""
        }, ensure_ascii=False, indent=2))
        sys.exit(2)

    query = sys.argv[1]
    result = search_book(query)

    # 결과 출력
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # Exit code 설정
    if result['status'] == 'success':
        sys.exit(0)
    elif result.get('code') == 'NOT_FOUND':
        sys.exit(1)
    else:
        sys.exit(2)


if __name__ == "__main__":
    main()
