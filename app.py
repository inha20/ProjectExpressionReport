"""
ProjectExpressionReport - Streamlit 메인 앱
언어 표현 빈도 분석 웹 인터페이스
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

from config import (
    PAGE_TITLE, PAGE_ICON, TOP_N_MIN, TOP_N_MAX,
    DEFAULT_TOP_N, NGRAM_LABELS, APP_DESCRIPTION, SUPPORTED_FILE_TYPES, MAX_FILE_SIZE_MB,
)
from analyzer import ExpressionAnalyzer
from report_generator import ReportGenerator
from text_file import decode_text

# ── 페이지 설정 ──
st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout="wide")


def setup_matplotlib_font():
    """시스템에서 한글 폰트를 탐지하여 matplotlib에 설정합니다."""
    korean_fonts = [
        f.name for f in fm.fontManager.ttflist
        if any(k in f.name for k in ["Malgun", "NanumGothic", "맑은", "나눔", "Gulim", "Dotum"])
    ]
    if korean_fonts:
        plt.rcParams["font.family"] = korean_fonts[0]
    plt.rcParams["axes.unicode_minus"] = False


def main():
    setup_matplotlib_font()

    # 좁은 화면에서 낱말 중간이 끊기지 않게 한다
    # Streamlit의 기본 규칙이 더 구체적이라 !important가 필요하다
    st.markdown("<style>h1, h2, h3, p { word-break: keep-all !important; overflow-wrap: break-word; }</style>",
                unsafe_allow_html=True)
    st.title(f"{PAGE_ICON} 언어 표현 분석기")
    st.markdown(APP_DESCRIPTION)

    # ── 사이드바 설정 ──
    st.sidebar.header("⚙️ 분석 설정")
    top_n = st.sidebar.slider("상위 표현 개수", TOP_N_MIN, TOP_N_MAX, DEFAULT_TOP_N)

    n_min = st.sidebar.number_input("N-gram 최소", min_value=1, max_value=5, value=1)
    n_max = st.sidebar.number_input("N-gram 최대", min_value=1, max_value=5, value=3)

    if n_max < n_min:
        st.sidebar.error("최대값은 최소값 이상이어야 합니다.")
        return

    st.sidebar.markdown("---")
    st.sidebar.markdown("**📖 리포트 다운로드**")
    report_format = st.sidebar.selectbox("리포트 형식", ["text", "html"])

    # 후원 페이지는 새 탭에서 열린다
    st.sidebar.markdown("---")
    st.sidebar.link_button("💛 후원하기", "https://inha20.github.io/support/?from=expression")

    # ── 입력 ──
    input_method = st.radio("입력 방식 선택", ["직접 입력", "파일 업로드"], horizontal=True)

    text = ""
    if input_method == "직접 입력":
        text = st.text_area(
            "분석할 텍스트를 입력하세요.",
            height=250,
            placeholder="여기에 텍스트를 붙여넣으세요...",
        )
    else:
        uploaded_file = st.file_uploader(
            "텍스트 파일을 업로드하세요.",
            type=SUPPORTED_FILE_TYPES,
        )
        if uploaded_file is not None:
            if uploaded_file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
                st.error(f"⚠️ 파일은 {MAX_FILE_SIZE_MB}MB까지 올릴 수 있습니다.")
            else:
                text = decode_text(uploaded_file.getvalue())
                if text is None:
                    st.error("⚠️ 파일의 글자를 읽지 못했습니다. UTF-8로 다시 저장해서 올려 주세요.")
                    text = ""

    # ── 분석 실행 ──
    # 버튼은 누른 그 순간에만 True라서 무엇을 어떻게 분석했는지와 그 결과를 기억해 둔다.
    # 그래야 리포트를 내려받거나 형식을 바꿔도 결과가 남고, 큰 파일을 다시 분석하지 않는다.
    request = (text, n_min, n_max, top_n)
    if st.button("🔍 표현 분석 시작", width="stretch"):
        if not text.strip():
            st.warning("⚠️ 텍스트를 입력하거나 파일을 업로드해 주세요.")
            return
        with st.spinner("분석 중..."):
            result = ExpressionAnalyzer().analyze(text, n_gram_range=(n_min, n_max), top_n=top_n)
        st.session_state.analyzed = (request, result)

    analyzed = st.session_state.get("analyzed")
    if analyzed and analyzed[0] == request:
        result = analyzed[1]
        report_gen = ReportGenerator()

        st.success("✅ 분석 완료!")

        # ── 통계 요약 ──
        col1, col2, col3 = st.columns(3)
        col1.metric("원문 길이", f"{result.source_length}자")
        col2.metric("총 토큰 수", f"{result.total_tokens}")
        col3.metric("고유 토큰 수", f"{result.unique_tokens}")

        st.markdown("---")

        # ── N-gram 결과 탭 ──
        tab_labels = [
            NGRAM_LABELS.get(n, f"{n}-gram") for n in range(n_min, n_max + 1)
        ]
        tabs = st.tabs(tab_labels)

        for i, n in enumerate(range(n_min, n_max + 1)):
            with tabs[i]:
                st.subheader(f"가장 빈번한 {n}-단어 표현")
                nr = result.ngram_results.get(n)
                if nr and nr.expressions:
                    df = pd.DataFrame(nr.expressions, columns=["표현", "빈도"])

                    col_table, col_chart = st.columns([1, 1.5])

                    with col_table:
                        st.dataframe(df, width="stretch", hide_index=True)

                    with col_chart:
                        fig, ax = plt.subplots(figsize=(8, max(3, len(df) * 0.4)))
                        colors = plt.cm.viridis(
                            [x / max(len(df), 1) for x in range(len(df))]
                        )
                        ax.barh(
                            df["표현"][::-1],
                            df["빈도"][::-1],
                            color=colors[::-1],
                        )
                        ax.set_xlabel("빈도")
                        ax.set_title(f"상위 {n}-단어 표현 빈도")
                        ax.spines["top"].set_visible(False)
                        ax.spines["right"].set_visible(False)
                        st.pyplot(fig)
                        plt.close(fig)
                else:
                    st.info("해당하는 데이터가 없습니다.")

        # ── 리포트 다운로드 ──
        st.markdown("---")
        report_content = report_gen.generate(result, format=report_format)
        file_ext = "html" if report_format == "html" else "txt"
        mime = "text/html" if report_format == "html" else "text/plain"

        st.download_button(
            label=f"📥 리포트 다운로드 (.{file_ext})",
            data=report_content,
            file_name=f"expression_report.{file_ext}",
            mime=mime,
            width="stretch",
        )


if __name__ == "__main__":
    main()
