# ProjectExpressionReport

쓴 글이나 발화 스크립트에서, 높은 빈도로 등장하는 표현을 분석하는 **구조화된 텍스트 분석 시스템**입니다.  
언어습관 교정 및 언어정보학 연구에 활용할 수 있습니다.

## 🔗 바로 써보기

**https://inha20.github.io/ProjectExpressionReport/**

로그인 없이 바로 쓸 수 있습니다. 접속이 없으면 서버가 꺼지므로, 위 주소는 대기 화면에서 서버를 깨운 뒤(보통 30초) 앱으로 넘겨 줍니다. 학생 크레딧으로 운영해서 예고 없이 중단될 수 있습니다. 배포 방법은 [ProjectWeatherCloth1의 Azure Container Apps 안내](https://github.com/inha20/ProjectWeatherCloth1#azure-container-apps)를 보세요.

## ✨ 주요 특징

- **N-gram 분석**: 1~5-gram 범위의 빈번한 표현 추출
- **Streamlit UI**: 직관적인 웹 인터페이스 (시각화 + 리포트 다운로드)
- **REST API**: FastAPI 기반 JSON API (`/api/analyze`, `/api/report`)
- **템플릿 리포트**: Jinja2 기반 텍스트/HTML 리포트 생성
- **모듈화 설계**: 토크나이저, 분석기, 리포트 생성기 분리 (확장 가능)

## 🏗️ 시스템 아키텍처

```
사용자 입력 (텍스트 / 파일)
        │
        ▼
┌───────────────┐
│  Tokenizer    │  ← 정규식 기반 (확장: KoNLPy 등)
└───────┬───────┘
        │ tokens
        ▼
┌───────────────┐
│  Analyzer     │  ← N-gram 생성 + 빈도 분석
└───────┬───────┘
        │ AnalysisResult
        ▼
┌───────────────┐
│  Report Gen   │  ← Jinja2 템플릿 (text / html)
└───────┬───────┘
        │
        ▼
   리포트 출력 (UI / API / 파일)
```

## 🚀 빠른 시작

### 방법 1: 원클릭 설치 (비전공자 추천)

1. `install.bat` 더블클릭 → 자동 설치
2. `run.bat` 더블클릭 → 브라우저에서 실행

### 방법 2: 명령어 설치

```bash
# 1. 라이브러리 설치
pip install -r requirements.txt

# 2. 웹 UI 실행
streamlit run app.py

# 3. (선택) REST API 서버 실행
python api_server.py
```

## 📂 파일 구조

```
ProjectExpressionReport/
├── app.py                 # Streamlit 메인 실행 파일
├── analyzer.py            # N-gram 분석 엔진
├── tokenizer.py           # 토크나이저 모듈
├── models.py              # 데이터 모델 (Request/Result)
├── report_generator.py    # Jinja2 리포트 생성기
├── api_server.py          # FastAPI REST API 서버
├── config.py              # 중앙 설정 관리
├── requirements.txt       # 의존성 목록
├── install.bat            # 원클릭 설치 (Windows)
├── run.bat                # 원클릭 실행 (Windows)
├── templates/
│   ├── report.txt         # 텍스트 리포트 템플릿
│   └── report.html        # HTML 리포트 템플릿
├── MANUAL.md              # 상세 사용자 매뉴얼
└── README.md              # 이 파일
```

## 🔌 REST API 사용법

API 서버 실행 후 (`python api_server.py`), Swagger 문서에서 테스트 가능:  
`http://localhost:8000/docs`

### POST /api/analyze

```json
// 요청
{
  "text": "우선 제가 생각하기에는 우선 사실 이게 사실 진짜 우선입니다.",
  "ngram_min": 1,
  "ngram_max": 3,
  "top_n": 5
}

// 응답
{
  "timestamp": "2026-03-23T15:55:00",
  "statistics": {
    "total_tokens": 10,
    "unique_tokens": 8,
    "source_length": 32
  },
  "ngram_results": {
    "1": {
      "n": 1,
      "expressions": [
        {"expression": "우선", "frequency": 3},
        {"expression": "사실", "frequency": 2}
      ]
    }
  }
}
```

### POST /api/report

```json
// 요청
{
  "text": "분석할 텍스트...",
  "format": "html"
}

// 응답
{
  "format": "html",
  "report": "<html>..."
}
```

## 🔧 확장 가이드

| 확장 방향 | 방법 |
|-----------|------|
| 형태소 분석 | `tokenizer.py`에 `KonlpyTokenizer` 구현 |
| 새 리포트 형식 | `templates/`에 템플릿 추가 |
| AI 리포트 생성 | `report_generator.py`에 LLM 기반 생성기 추가 |
| 플러그인 구조 | `BaseTokenizer` 인터페이스 확장 |

---
Developed for language habit correction and linguistic research.

## 컨테이너·쿠버네티스 배포

### Docker Compose
```bash
docker compose up -d --build
```
접속: 화면 http://localhost:8501 , API 문서 http://localhost:8000/docs

### Kubernetes (minikube) + Argo CD
> **이미지 공개 설정:** ghcr.io에 처음 게시한 패키지는 기본이 비공개라서 그대로 두면 Pod가 `ImagePullBackOff`가 됩니다.
> GitHub 프로필 → Packages → `expressionreport` → Package settings → Change visibility → **Public** 으로 바꾼 뒤 배포하세요.

```bash
kubectl create namespace expressionreport
kubectl apply -f argocd-application.yaml   # Argo CD 설치 후
```
Argo CD 없이 올리려면 `kubectl apply -n expressionreport -f k8s/`.

새 버전 배포: PR 머지 → Actions가 `ghcr.io/inha20/expressionreport:<커밋 해시>` 게시 → `k8s/`의 이미지 태그를 바꾸는 PR 머지 → Argo CD 반영.
