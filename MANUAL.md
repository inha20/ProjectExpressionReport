# ProjectExpressionReport 사용 설명서

본 프로그램은 사용자의 언어 습관을 분석하고 교정하기 위한 텍스트 분석 도구입니다.

## 1. 사전 준비

- **Python 3.8 이상** 필요 (추천: 3.10+)
- Python 설치 주소: https://www.python.org/downloads/

> ⚠️ **중요**: Python 설치 시 **"Add Python to PATH"** 체크박스에 반드시 체크하세요!

## 2. 설치 방법

### 방법 A: 원클릭 설치 (추천)

1. 파일 탐색기에서 프로젝트 폴더를 엽니다
2. `install.bat` 파일을 **더블클릭**합니다
3. 설치가 자동으로 완료됩니다

### 방법 B: 직접 설치

1. **시작 메뉴** → `cmd` 검색 → **명령 프롬프트** 실행
2. 프로젝트 폴더로 이동:
   ```
   cd 프로젝트가_있는_경로\ProjectExpressionReport
   ```
3. 설치 명령어 입력:
   ```
   pip install -r requirements.txt
   ```

## 3. 실행 방법

### 방법 A: 원클릭 실행 (추천)

`run.bat` 파일을 **더블클릭**하면 브라우저에서 자동으로 열립니다.

### 방법 B: 직접 실행

명령 프롬프트에서:
```
streamlit run app.py
```

### 방법 C: REST API 서버 실행

```
python api_server.py
```
→ `http://localhost:8000/docs` 에서 API 문서 확인 가능

## 4. 주요 기능 설명

### 웹 인터페이스 (Streamlit)

| 기능 | 설명 |
|------|------|
| 직접 입력 | 텍스트를 복사/붙여넣기 |
| 파일 업로드 | `.txt` 파일 업로드 |
| N-gram 범위 설정 | 1~5 단어 조합 분석 |
| 상위 표현 개수 | 5~50개 사이 조절 |
| 통계 요약 | 원문 길이, 총 토큰, 고유 토큰 수 표시 |
| 시각화 | 빈도 막대 그래프 |
| 리포트 다운로드 | 텍스트(.txt) 또는 HTML(.html) 형식 |

### REST API

- `POST /api/analyze` → JSON 형식 분석 결과
- `POST /api/report` → 리포트 생성 (text / html)
- Swagger UI: `http://localhost:8000/docs`

## 5. 분석 팁

- "사실", "우선", "진짜"와 같은 무의식적 습관어를 찾아보세요
- 긴 글이나 대화 스크립트를 분석할 때 더욱 효과적입니다
- 2-gram, 3-gram 분석으로 자주 반복하는 구절을 발견할 수 있습니다

## 6. 프로그램 종료

- 웹 UI: 명령 프롬프트에서 `Ctrl + C`
- API 서버: 마찬가지로 `Ctrl + C`

## 7. 문제 해결

| 증상 | 해결 방법 |
|------|-----------|
| `python`을 찾을 수 없음 | Python 설치 후 PATH 설정 확인 |
| `pip`를 찾을 수 없음 | `python -m pip install -r requirements.txt` 시도 |
| 한글 깨짐 (그래프) | 시스템에 맑은 고딕 또는 나눔고딕 폰트 필요 |
| 포트 충돌 | `config.py`에서 `API_PORT` 변경 |
