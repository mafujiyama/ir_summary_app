# app/nodes/analyze_financials.py
from textwrap import shorten
from app.state import IRState
from app.config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI


def analyze_financials_node(state: IRState) -> IRState:
    """
    PDFテキストがあればそれを解析、
    なければ会社名だけから一般的な業績・事業概要を要約するフォールバック。
    """
    company = state.get("company", "")
    pdf_texts = state.get("pdf_texts", [])

    llm = ChatOpenAI(
        model="gpt-4.1-mini",  # お好きなモデルに
        api_key=OPENAI_API_KEY,
        temperature=0.1,
    )

    # ▼ 1. PDFが取れている場合 → その内容を解析
    if pdf_texts:
        joined_text = "\n\n".join(pdf_texts)
        context = shorten(joined_text, width=12000, placeholder="...")

        prompt = (
            "以下は日本株企業の決算短信・決算説明資料などIR資料のテキストです。\n"
            "売上・営業利益・経常利益・当期純利益のトレンド、セグメント別の特徴、"
            "財務健全性（自己資本比率や負債水準のイメージ）、経営陣のスタンス（保守的／攻め）"
            "と今後の注目ポイントを、日本語で箇条書きで要約してください。\n\n"
            f"{context}"
        )
        resp = llm.invoke(prompt)
        state["analysis_raw"] = resp.content
        return state

    # ▼ 2. PDFが1つも取れていない場合 → 会社名ベースのフォールバック要約
    if not company:
        # 会社名すらない場合は諦める
        state["error"] = (state.get("error", "") + "\nNo company name").strip()
        return state

    prompt = (
        "あなたは日本株のアナリストです。\n"
        "公開情報と一般的な知識に基づき、以下の企業について、"
        "直近数年の業績傾向（増収減益など）、主要事業の特徴、"
        "強み・リスク要因、今後の注目ポイントを日本語で5〜8行程度で要約してください。\n\n"
        f"企業名: {company}"
    )

    resp = llm.invoke(prompt)
    state["analysis_raw"] = resp.content
    return state
