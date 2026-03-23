"""
ProjectExpressionReport - 리포트 생성 모듈
Jinja2 템플릿 기반 리포트 생성기
"""

import os
from typing import Optional

from jinja2 import Environment, FileSystemLoader, select_autoescape

from config import REPORT_TEMPLATE_DIR, REPORT_TEXT_TEMPLATE, REPORT_HTML_TEMPLATE
from models import AnalysisResult


class ReportGenerator:
    """
    Jinja2 템플릿 엔진을 활용한 리포트 생성기.

    - 텍스트 리포트 / HTML 리포트 지원
    - 커스텀 템플릿 확장 가능
    """

    def __init__(self, template_dir: Optional[str] = None):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self._template_dir = template_dir or os.path.join(base_dir, REPORT_TEMPLATE_DIR)
        self._env = Environment(
            loader=FileSystemLoader(self._template_dir),
            autoescape=select_autoescape(["html"]),
        )

    def generate_text(self, result: AnalysisResult) -> str:
        """텍스트 형식의 분석 리포트를 생성합니다."""
        template = self._env.get_template(REPORT_TEXT_TEMPLATE)
        return template.render(result=result)

    def generate_html(self, result: AnalysisResult) -> str:
        """HTML 형식의 분석 리포트를 생성합니다."""
        template = self._env.get_template(REPORT_HTML_TEMPLATE)
        return template.render(result=result)

    def generate(self, result: AnalysisResult, format: str = "text") -> str:
        """지정된 형식으로 리포트를 생성합니다."""
        generators = {
            "text": self.generate_text,
            "html": self.generate_html,
        }
        generator = generators.get(format)
        if generator is None:
            raise ValueError(f"지원하지 않는 형식입니다: {format}. 지원 형식: {list(generators.keys())}")
        return generator(result)
