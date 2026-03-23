"""
ProjectExpressionReport - 분석 엔진 모듈
N-gram 기반 텍스트 표현 빈도 분석
"""

from collections import Counter
from typing import List, Optional

from config import DEFAULT_NGRAM_MIN, DEFAULT_NGRAM_MAX, DEFAULT_TOP_N
from models import AnalysisRequest, AnalysisResult, NgramResult
from tokenizer import BaseTokenizer, RegexTokenizer


class ExpressionAnalyzer:
    """
    텍스트에서 빈번한 표현을 추출하는 분석 엔진.

    - 토크나이저를 주입받아 확장 가능 (DI)
    - 구조화된 AnalysisResult 반환
    """

    def __init__(self, tokenizer: Optional[BaseTokenizer] = None):
        self._tokenizer = tokenizer or RegexTokenizer()

    def analyze(
        self,
        text: str,
        n_gram_range: tuple = (DEFAULT_NGRAM_MIN, DEFAULT_NGRAM_MAX),
        top_n: int = DEFAULT_TOP_N,
    ) -> AnalysisResult:
        """
        텍스트를 분석하여 구조화된 결과를 반환합니다.

        :param text: 입력 텍스트
        :param n_gram_range: (최소 n, 최대 n) 범위
        :param top_n: 상위 표현 개수
        :return: AnalysisResult 구조체
        """
        request = AnalysisRequest(
            text=text,
            ngram_min=n_gram_range[0],
            ngram_max=n_gram_range[1],
            top_n=top_n,
        )
        return self.analyze_from_request(request)

    def analyze_from_request(self, request: AnalysisRequest) -> AnalysisResult:
        """AnalysisRequest 객체로부터 분석를 수행합니다."""
        request.validate()

        tokens = self._tokenizer.tokenize(request.text)

        result = AnalysisResult(
            total_tokens=len(tokens),
            unique_tokens=len(set(tokens)),
            source_length=len(request.text),
        )

        for n in range(request.ngram_min, request.ngram_max + 1):
            ngrams = self._generate_ngrams(tokens, n)
            counter = Counter(ngrams)
            result.ngram_results[n] = NgramResult(
                n=n,
                expressions=counter.most_common(request.top_n),
            )

        return result

    @staticmethod
    def _generate_ngrams(tokens: List[str], n: int) -> List[str]:
        """토큰 리스트로부터 n-gram 문자열을 생성합니다."""
        if len(tokens) < n:
            return []
        return [" ".join(tokens[i : i + n]) for i in range(len(tokens) - n + 1)]


if __name__ == "__main__":
    sample = "우선 제가 생각하기에는 우선 사실 이게 사실 진짜 우선입니다."
    analyzer = ExpressionAnalyzer()
    result = analyzer.analyze(sample)

    print(f"총 토큰: {result.total_tokens}, 고유 토큰: {result.unique_tokens}")
    for n, nr in result.ngram_results.items():
        print(f"\n{n}-grams:")
        for expr, freq in nr.expressions:
            print(f"  {expr}: {freq}")
