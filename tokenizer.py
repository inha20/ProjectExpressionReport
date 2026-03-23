"""
ProjectExpressionReport - 토크나이저 모듈
확장 가능한 토크나이저 인터페이스 및 구현체
"""

import re
from abc import ABC, abstractmethod
from typing import List

from config import DEFAULT_TOKEN_PATTERN


class BaseTokenizer(ABC):
    """토크나이저 추상 인터페이스 (확장성 보장)"""

    @abstractmethod
    def tokenize(self, text: str) -> List[str]:
        """텍스트를 토큰 리스트로 변환"""
        ...


class RegexTokenizer(BaseTokenizer):
    """
    정규식 기반 토크나이저.
    한글, 영문, 숫자를 토큰 단위로 분리합니다.
    """

    def __init__(self, pattern: str = DEFAULT_TOKEN_PATTERN):
        self._pattern = re.compile(pattern)

    def tokenize(self, text: str) -> List[str]:
        if not text:
            return []
        return self._pattern.findall(text)

    def __repr__(self) -> str:
        return f"RegexTokenizer(pattern={self._pattern.pattern!r})"


# ── 확장 예시 (향후 KoNLPy 연동 시) ──
# class KonlpyTokenizer(BaseTokenizer):
#     """KoNLPy 기반 형태소 분석 토크나이저"""
#     def __init__(self, tagger_name: str = "Okt"):
#         from konlpy.tag import Okt, Komoran
#         taggers = {"Okt": Okt, "Komoran": Komoran}
#         self._tagger = taggers[tagger_name]()
#
#     def tokenize(self, text: str) -> List[str]:
#         return self._tagger.morphs(text)
