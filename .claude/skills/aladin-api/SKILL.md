---
name: aladin-api
description: 알라딘 Open API를 사용하여 한국 도서 정보를 검색합니다.
allowed-tools: Bash, Read, Write
---

# 알라딘 API 스킬

알라딘 Open API를 활용하여 한국에서 판매되는 도서의 정보를 검색하고 수집하는 스킬입니다.

## 환경 설정

### 필수 환경변수
- `ALADIN_TTB_KEY`: 알라딘 Open API TTBKey (필수)
  - 발급: https://www.aladin.co.kr/ttb/wblog_manage.aspx

## 사용 가능한 스크립트

### 1. 책 검색 (aladin_search.py)

```bash
python scripts/aladin_search.py "책 제목"
```

**입력**: 검색할 책 제목 (한글 또는 영문)

**출력**: JSON 형식
```json
{
  "status": "success",
  "book": {
    "title": "책 제목",
    "author": "저자",
    "publisher": "출판사",
    "pubDate": "출판일",
    "cover": "표지 이미지 URL (일반)",
    "coverLarge": "표지 이미지 URL (대형)",
    "description": "책 설명",
    "isbn": "ISBN",
    "isbn13": "ISBN13",
    "priceStandard": 정가,
    "link": "알라딘 상품 페이지 URL"
  }
}
```

**에러 출력**:
```json
{
  "status": "error",
  "code": "NOT_FOUND",
  "message": "검색 결과가 없습니다."
}
```

**Exit codes**:
- 0: 성공
- 1: 검색 결과 없음
- 2: API 오류

### 2. 이미지 다운로드 (download_image.py)

```bash
python scripts/download_image.py "이미지URL" "저장경로"
```

**입력**:
- 첫 번째 인자: 다운로드할 이미지 URL
- 두 번째 인자: 저장할 파일 경로

**출력**: 성공 시 저장된 파일 경로 출력

**예시**:
```bash
python scripts/download_image.py "https://image.aladin.co.kr/product/123/cover.jpg" "output/covers/book1.jpg"
```

**Exit codes**:
- 0: 성공
- 1: 다운로드 실패

### 3. HTML을 이미지로 렌더링 (render_to_image.py)

```bash
python scripts/render_to_image.py "input.html" "output.png"
```

**입력**:
- 첫 번째 인자: 렌더링할 HTML 파일 경로
- 두 번째 인자: 출력 PNG 파일 경로

**설정**:
- Viewport: 1080 x 1350 (인스타그램 세로형)
- Device scale factor: 2 (고해상도)

**Exit codes**:
- 0: 성공
- 1: 렌더링 실패

## 알라딘 API 상세

### API 엔드포인트
- 상품 검색: `http://www.aladin.co.kr/ttb/api/ItemSearch.aspx`
- 상품 조회: `http://www.aladin.co.kr/ttb/api/ItemLookUp.aspx`

### 주요 파라미터
- `ttbkey`: API 인증키
- `Query`: 검색어
- `QueryType`: 검색 타입 (Keyword, Title, Author)
- `MaxResults`: 최대 결과 수 (1-50)
- `Output`: 출력 형식 (xml, js)
- `Cover`: 표지 크기 (Big, MidBig, Mid, Small, Mini, None)

### Rate Limiting
- 분당 호출 제한이 있으므로 연속 호출 시 0.5초 간격 권장

## 사용 예시

### 책 검색 후 표지 다운로드
```bash
# 1. 책 검색
result=$(python scripts/aladin_search.py "사피엔스")

# 2. 결과에서 표지 URL 추출 후 다운로드
python scripts/download_image.py "$cover_url" "output/covers/sapiens.jpg"
```

### 인스타그램 이미지 생성
```bash
# 1. HTML 디자인 준비 (별도 생성)
# 2. PNG로 렌더링
python scripts/render_to_image.py output/instagram_design.html output/instagram_post.png
```

## 문제 해결

### API 키 오류
- 환경변수 ALADIN_TTB_KEY가 설정되어 있는지 확인
- API 키가 유효한지 알라딘 사이트에서 확인

### 이미지 다운로드 실패
- URL이 유효한지 확인
- 네트워크 연결 상태 확인
- 저장 경로의 디렉토리가 존재하는지 확인

### 렌더링 실패
- Playwright가 설치되어 있는지 확인: `playwright install chromium`
- HTML 파일이 유효한 형식인지 확인
