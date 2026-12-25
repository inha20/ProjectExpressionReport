import unittest
from unittest import mock

from streamlit.testing.v1 import AppTest

from analyzer import ExpressionAnalyzer
from text_file import decode_text

SENTENCE = "사실 저는 사실 이게 좋다고 생각합니다"


class DecodeTest(unittest.TestCase):
    def test_reads_common_korean_encodings(self):
        for encoding in ("utf-8", "utf-8-sig", "cp949", "utf-16"):
            self.assertEqual(decode_text(SENTENCE.encode(encoding)), SENTENCE, encoding)

    def test_unreadable_file(self):
        self.assertIsNone(decode_text(b"\x81\x20\xff\x00\xc0"))


class ScreenTest(unittest.TestCase):
    def test_result_stays_after_other_clicks(self):
        with mock.patch.object(ExpressionAnalyzer, "analyze", autospec=True,
                               side_effect=ExpressionAnalyzer.analyze) as analyze:
            at = AppTest.from_file("../app.py", default_timeout=60).run()
            at.text_area[0].set_value(SENTENCE)
            at.button[0].click().run()
            self.assertEqual(len(at.metric), 3)
            # 리포트 형식을 바꾸면 화면이 다시 그려지지만, 다시 분석하지 않고 결과를 남겨야 한다
            at.selectbox[0].set_value("html").run()
            self.assertEqual(len(at.metric), 3)
            self.assertEqual(analyze.call_count, 1)
        # 글을 고치면 이전 결과는 치운다
        at.text_area[0].set_value("다른 글").run()
        self.assertEqual(len(at.metric), 0)
        self.assertEqual(len(at.exception), 0)


if __name__ == "__main__":
    unittest.main()
