# app/nodes/extract_pdf.py
from typing import List
import io

import httpx
from pypdf import PdfReader

from app.state import IRState


def extract_pdf_node(state: IRState) -> IRState:
    """
    TDnet から取得した PDF(URL) をダウンロードし、テキスト抽出するノード。
    """
    urls = state.get("tdnet_urls", [])
    pdf_texts: List[str] = []

    for url in urls:
        try:
            resp = httpx.get(url, timeout=30.0, follow_redirects=True)
            resp.raise_for_status()

            # PDF を読み込み
            reader = PdfReader(io.BytesIO(resp.content))
            text = ""

            for page in reader.pages:
                text += page.extract_text() or ""

            pdf_texts.append(text)

        except Exception as e:
            state["error"] = f"Failed to fetch/parse PDF: {url} ({e})"
            return state

    state["pdf_texts"] = pdf_texts
    return state
