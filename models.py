"""
ProjectExpressionReport - 데이터 모델 모듈
구조화된 입력/출력 데이터 정의 (dataclass 기반)
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Tuple

from config import DEFAULT_NGRAM_MIN, DEFAULT_NGRAM_MAX, DEFAULT_TOP_N


@dataclass
class AnalysisRequest:
    """분석 요청 데이터 모델"""
    text: str
    ngram_min: int = DEFAULT_NGRAM_MIN
    ngram_max: int = DEFAULT_NGRAM_MAX
    top_n: int = DEFAULT_TOP_N

    def validate(self) -> None:
        """입력 데이터 유효성 검사"""
        if not self.text or not self.text.strip():
            raise ValueError("분석할 텍스트가 비어 있습니다.")
        if self.ngram_min < 1:
            raise ValueError("N-gram 최소값은 1 이상이어야 합니다.")
        if self.ngram_max < self.ngram_min:
            raise ValueError("N-gram 최대값은 최소값 이상이어야 합니다.")
        if self.top_n < 1:
            raise ValueError("top_n은 1 이상이어야 합니다.")


@dataclass
class NgramResult:
    """단일 N-gram 분석 결과"""
    n: int
    expressions: List[Tuple[str, int]] = field(default_factory=list)

    @property
    def total_count(self) -> int:
        """전체 빈도 합계"""
        return sum(freq for _, freq in self.expressions)


@dataclass
class AnalysisResult:
    """전체 분석 결과 데이터 모델"""
    ngram_results: Dict[int, NgramResult] = field(default_factory=dict)
    total_tokens: int = 0
    unique_tokens: int = 0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    source_length: int = 0

    def to_dict(self) -> dict:
        """JSON 직렬화용 딕셔너리 변환"""
        return {
            "timestamp": self.timestamp,
            "statistics": {
                "total_tokens": self.total_tokens,
                "unique_tokens": self.unique_tokens,
                "source_length": self.source_length,
            },
            "ngram_results": {
                str(n): {
                    "n": nr.n,
                    "total_count": nr.total_count,
                    "expressions": [
                        {"expression": expr, "frequency": freq}
                        for expr, freq in nr.expressions
                    ],
                }
                for n, nr in self.ngram_results.items()
            },
        }
