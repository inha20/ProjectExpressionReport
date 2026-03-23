"""
ProjectExpressionReport - 설정 모듈
중앙 집중식 설정 관리로 하드코딩 제거
"""

# ── N-gram 분석 기본값 ──
DEFAULT_NGRAM_MIN = 1
DEFAULT_NGRAM_MAX = 3
DEFAULT_TOP_N = 10

# ── 토크나이저 ──
DEFAULT_TOKEN_PATTERN = r'[가-힣a-zA-Z0-9]+'

# ── 파일 업로드 ──
SUPPORTED_FILE_TYPES = ["txt"]
MAX_FILE_SIZE_MB = 10

# ── Streamlit UI ──
PAGE_TITLE = "ProjectExpressionReport"
PAGE_ICON = "📝"
TOP_N_MIN = 5
TOP_N_MAX = 50

# ── API 서버 ──
API_HOST = "0.0.0.0"
API_PORT = 8000
API_VERSION = "v1"

# ── 리포트 ──
REPORT_TEMPLATE_DIR = "templates"
REPORT_TEXT_TEMPLATE = "report.txt"
REPORT_HTML_TEMPLATE = "report.html"

# ── 앱 정보 ──
APP_NAME = "ProjectExpressionReport"
APP_VERSION = "2.0.0"
APP_DESCRIPTION = (
    "쓴 글이나 발화 스크립트에서, 높은 빈도로 등장하는 표현을 분석하는 "
    "구조화된 텍스트 분석 시스템입니다."
)

# ── N-gram 라벨 ──
NGRAM_LABELS = {
    1: "1-word (단어)",
    2: "2-word (구)",
    3: "3-word (표현)",
}
