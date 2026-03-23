"""
ProjectExpressionReport - REST API 서버
FastAPI 기반 분석 API (JSON 입출력)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from config import APP_NAME, APP_VERSION, APP_DESCRIPTION, DEFAULT_NGRAM_MIN, DEFAULT_NGRAM_MAX, DEFAULT_TOP_N
from analyzer import ExpressionAnalyzer
from report_generator import ReportGenerator

# ── FastAPI 앱 ──
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)

# ── 싱글톤 인스턴스 ──
analyzer = ExpressionAnalyzer()
report_gen = ReportGenerator()


# ── 요청/응답 스키마 (Pydantic) ──
class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1, description="분석할 텍스트")
    ngram_min: int = Field(DEFAULT_NGRAM_MIN, ge=1, description="N-gram 최소 크기")
    ngram_max: int = Field(DEFAULT_NGRAM_MAX, ge=1, description="N-gram 최대 크기")
    top_n: int = Field(DEFAULT_TOP_N, ge=1, description="상위 표현 개수")


class ReportRequest(BaseModel):
    text: str = Field(..., min_length=1, description="분석할 텍스트")
    ngram_min: int = Field(DEFAULT_NGRAM_MIN, ge=1)
    ngram_max: int = Field(DEFAULT_NGRAM_MAX, ge=1)
    top_n: int = Field(DEFAULT_TOP_N, ge=1)
    format: Optional[str] = Field("text", description="리포트 형식: text 또는 html")


# ── 엔드포인트 ──
@app.get("/")
def root():
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "description": APP_DESCRIPTION,
        "endpoints": {
            "POST /api/analyze": "텍스트 분석 (JSON 결과)",
            "POST /api/report": "텍스트 분석 + 리포트 생성",
        },
    }


@app.post("/api/analyze")
def analyze_text(req: AnalyzeRequest):
    """텍스트를 분석하고 구조화된 JSON 결과를 반환합니다."""
    try:
        result = analyzer.analyze(
            text=req.text,
            n_gram_range=(req.ngram_min, req.ngram_max),
            top_n=req.top_n,
        )
        return result.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/report")
def generate_report(req: ReportRequest):
    """텍스트를 분석하고 지정된 형식의 리포트를 반환합니다."""
    try:
        result = analyzer.analyze(
            text=req.text,
            n_gram_range=(req.ngram_min, req.ngram_max),
            top_n=req.top_n,
        )
        report_content = report_gen.generate(result, format=req.format)
        return {
            "format": req.format,
            "report": report_content,
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    from config import API_HOST, API_PORT

    print(f"🚀 {APP_NAME} API 서버 시작: http://{API_HOST}:{API_PORT}")
    print(f"📖 API 문서: http://localhost:{API_PORT}/docs")
    uvicorn.run(app, host=API_HOST, port=API_PORT)
