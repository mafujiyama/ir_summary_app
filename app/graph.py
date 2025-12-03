# app/graph.py
from langgraph.graph import StateGraph, END
from app.state import IRState
from app.nodes.fetch_tdnet import fetch_tdnet_node
from app.nodes.extract_pdf import extract_pdf_node
from app.nodes.analyze_financials import analyze_financials_node
from app.nodes.summarize import summarize_node


def build_graph():
    """LangGraphのStateGraphを構築して返す"""
    workflow = StateGraph(IRState)

    # ノード登録
    workflow.add_node("fetch_tdnet", fetch_tdnet_node)
    workflow.add_node("extract_pdf", extract_pdf_node)
    workflow.add_node("analyze_financials", analyze_financials_node)
    workflow.add_node("summarize", summarize_node)

    # エントリポイント
    workflow.set_entry_point("fetch_tdnet")

    # エッジ定義
    workflow.add_edge("fetch_tdnet", "extract_pdf")
    workflow.add_edge("extract_pdf", "analyze_financials")
    workflow.add_edge("analyze_financials", "summarize")
    workflow.add_edge("summarize", END)

    # CheckpointerやMiddlewareを入れるならここで設定
    app = workflow.compile()
    return app


# API / Studio 両方から使いやすいように、グローバルに1つ作っておく
graph_app = build_graph()
