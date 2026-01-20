#!/usr/bin/env python3
"""
URL에서 이미지를 다운로드하는 스크립트

사용법:
    python download_image.py "이미지URL" "저장경로"

출력:
    성공 시 저장된 파일 경로 출력

Exit codes:
    0: 성공
    1: 다운로드 실패
"""

import os
import sys
import urllib.request
import urllib.error


def download_image(url: str, save_path: str) -> dict:
    """URL에서 이미지를 다운로드하여 저장"""

    try:
        # 저장 디렉토리 확인 및 생성
        save_dir = os.path.dirname(save_path)
        if save_dir and not os.path.exists(save_dir):
            os.makedirs(save_dir)

        # User-Agent 헤더 추가 (일부 서버에서 필요)
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

        request = urllib.request.Request(url, headers=headers)

        # 이미지 다운로드
        with urllib.request.urlopen(request, timeout=30) as response:
            image_data = response.read()

            # 파일 저장
            with open(save_path, 'wb') as f:
                f.write(image_data)

        # 파일 크기 확인
        file_size = os.path.getsize(save_path)

        return {
            "status": "success",
            "path": save_path,
            "size": file_size
        }

    except urllib.error.URLError as e:
        return {
            "status": "error",
            "code": "NETWORK_ERROR",
            "message": f"네트워크 오류: {str(e)}"
        }
    except IOError as e:
        return {
            "status": "error",
            "code": "FILE_ERROR",
            "message": f"파일 저장 오류: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "code": "UNKNOWN_ERROR",
            "message": f"알 수 없는 오류: {str(e)}"
        }


def main():
    # 인자 확인
    if len(sys.argv) < 3:
        print("사용법: python download_image.py \"이미지URL\" \"저장경로\"")
        print("예시: python download_image.py \"https://example.com/image.jpg\" \"output/image.jpg\"")
        sys.exit(1)

    url = sys.argv[1]
    save_path = sys.argv[2]

    result = download_image(url, save_path)

    if result['status'] == 'success':
        print(f"성공: {result['path']} ({result['size']} bytes)")
        sys.exit(0)
    else:
        print(f"실패: {result['message']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
