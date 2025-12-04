# app/nodes/fetch_tdnet.py
from typing import List
from app.state import IRState
from app.nodes.tdnet_utils import fetch_tdnet_rss, parse_tdnet_rss_for_company


def fetch_tdnet_node(state: IRState) -> IRState:
    """
    TDnetのRSSから、
    特定企業の「最新の決算短信 等PDF」を抽出する
    """
    company = state.get("company", "")
    if not company:
        state["error"] = "company is empty"
        return state

    try:
        rss_xml = fetch_tdnet_rss()

        # 企業名（または銘柄コード）がタイトルに含まれるPDFを抽出
        urls: List[str] = parse_tdnet_rss_for_company(rss_xml, company)

        if not urls:
            state["error"] = f"TDnetに {company} のPDF開示が見つかりませんでした。"
            state["tdnet_urls"] = []
            return state

        # 最新1件だけ使用（必要なら複数でもOK）
        state["tdnet_urls"] = urls[:1]

        return state

    except Exception as e:
        state["error"] = f"TDnet RSS取得中にエラー発生: {e}"
        state["tdnet_urls"] = []
        return state

rss_xml = fetch_tdnet_rss()
print("=== TDNET RSS (first 500 chars) ===")
print(rss_xml[:500])
