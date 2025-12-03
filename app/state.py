# app/state.py
from typing import TypedDict, List

class IRState(TypedDict, total=False):
    # 入力
    company: str

    # 中間結果
    tdnet_urls: List[str]
    pdf_texts: List[str]
    analysis_raw: str
    analysis_summary: str

    # 最終的な要約（必要なら）
    summary: str

    # エラー情報
    error: str
