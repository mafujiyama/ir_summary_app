# app/nodes/summarize.py
from app.state import IRState
from app.config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI


def summarize_node(state: IRState) -> IRState:
    """一次分析結果を短くまとめるノード"""
    analysis_raw = state.get("analysis_raw", "")
    if not analysis_raw:
        state["error"] = (state.get("error", "") + "\nNo analysis_raw").strip()
        return state

    llm = ChatOpenAI(
        model="gpt-4.1-mini",
        api_key=OPENAI_API_KEY,
        temperature=0.2,
    )

    prompt = (
        "以下の分析結果を元に、個人投資家向けに3〜6行程度の日本語サマリーを作成してください。\n"
        "・直近の業績傾向（増収減益など）\n"
        "・利益率や財務健全性のざっくり評価\n"
        "・今後の注目点（経営のスタンス）\n\n"
        f"{analysis_raw}"
    )

    resp = llm.invoke(prompt)
    state["analysis_summary"] = resp.content
    return state
