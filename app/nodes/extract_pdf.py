# app/nodes/extract_pdf.py
from typing import List
import io
import httpx
from pypdf import PdfReader
from app.state import IRState


def extract_pdf_node(state: IRState) -> IRState:
    """TDnetのPDFからテキストを抽出するノード（簡易版）"""
    urls = state.get("tdnet_urls", [])
    texts: List[str] = []

    for url in urls:
        try:
            resp = httpx.get(url, timeout=30.0)
            resp.raise_for_status()
            pdf_bytes = io.BytesIO(resp.content)
            reader = PdfReader(pdf_bytes)

            pages_text = []
            for page in reader.pages:
                pages_text.append(page.extract_text() or "")

            texts.append("\n".join(pages_text))

        except Exception as e:
            # とりあえずログ兼ねてerrorに追記
            msg = f"Failed to fetch/parse PDF: {url} ({e})"
            state["error"] = (state.get("error", "") + "\n" + msg).strip()

    state["pdf_texts"] = texts
    return state
