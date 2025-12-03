# app/api.py
from typing import Any, Dict

from fastapi import FastAPI
from pydantic import BaseModel
from app.graph import graph_app


class IRRequest(BaseModel):
    company: str


class IRResponse(BaseModel):
    company: str
    summary: str
    debug_state: Dict[str, Any]


api = FastAPI(title="IR LangGraph TDnet PoC")


@api.post("/ir-report", response_model=IRResponse)
def ir_report(req: IRRequest):
    """
    会社名/銘柄コードから IR 要約レポートを生成するエンドポイント
    """
    try:
        # LangGraph に渡す初期 state
        initial_state = {"company": req.company}

        # LangGraph のグラフを実行
        raw_result = graph_app.invoke(initial_state)

        # LangGraph は TypedDict(dict) を返す想定
        if isinstance(raw_result, dict):
            result: Dict[str, Any] = raw_result
        else:
            # 想定外の型なら文字列化
            result = {"value": repr(raw_result)}

    except Exception as e:
        # 例外時も 500 を返さず、state にエラー内容を詰めて返す
        result = {
            "company": req.company,
            "error": f"{type(e).__name__}: {e}",
        }

    # 要約の優先順位：
    # 1. analysis_summary
    # 2. analysis_raw
    # 3. フォールバックメッセージ
    summary = (
        result.get("analysis_summary")
        or result.get("analysis_raw")
        or f"まだIR本文の取得処理が未実装のため、{req.company} の詳細な要約は生成できませんでした。"
    )

    # ★ ここでは summary にエラー文を付けない
    # エラー情報は debug_state["error"] にだけ残す

    return IRResponse(
        company=req.company,
        summary=summary,
        debug_state=result,
    )
