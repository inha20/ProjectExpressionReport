"""업로드한 텍스트 파일 읽기."""

from typing import Optional


def decode_text(data: bytes) -> Optional[str]:
    """파일 내용을 글로 바꾼다. 읽을 수 없으면 None.

    메모장에서 ANSI(CP949)나 유니코드(UTF-16)로 저장한 파일도 받는다.
    """
    encodings = ["utf-16"] if data.startswith((b"\xff\xfe", b"\xfe\xff")) else ["utf-8-sig", "cp949"]
    for encoding in encodings:
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return None
