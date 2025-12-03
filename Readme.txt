------------------ IR要約エージェント ------------------
# IR LangGraph TDnet PoC

日本株のTDnet開示情報（決算短信など）を元に、LangGraphでIR要約エージェントを構築するPoC。

## セットアップ

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-xxxx  # 必要に応じて
uvicorn app.api:api --reload


🔳ディレクトリ構成
ir_summary_app/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── state.py
│   ├── nodes/
│   │   ├── __init__.py
│   │   ├── fetch_tdnet.py
│   │   ├── extract_pdf.py
│   │   ├── analyze_financials.py
│   │   └── summarize.py
│   ├── graph.py          # LangGraphのStateGraph定義
│   ├── api.py            # FastAPIエンドポイント（/ir-report）
│   └── studio_entry.py   # LangGraph Studio用のエントリ
├── requirements.txt
├── Dockerfile
└── README.md

🔳実行手順　（SwaggerでIR要約を試す）※mac版
１. Dockerイメージをビルド
cd ~/Desktop/ir_summary_app
docker build -t ir_summary_app .
　成功すると表示される→ naming to docker.io/library/ir_summary_app:latest

２. Dockerコンテナを起動(FastAPIを起動)
※xxxxxxxxxxにはOPENAI_API_KEYを設定
docker run --rm -p 8000:8000 \
  -e OPENAI_API_KEY=sk-xxxxxxxxxx \
  ir_summary_app
 成功すると表示される→ INFO:     Uvicorn running on http://0.0.0.0:8000

３. Swagger UIを開く
  http://localhost:8000/docs

４. IR要約を試す
　Swagger の画面で：
　・POST /ir-report をクリック
　・Try it out を押す
　・リクエストボディを入力：↓例
{
  "company": "トヨタ自動車"
}
　・Executeを押下

５. レスポンスを確認
　以下のようなJSONが返却される
{
  "company": "トヨタ自動車",
  "summary": "（AIによる概要要約）",
  "debug_state": {
    "tdnet_urls": [...],
    "pdf_texts": [...],
    "analysis_raw": "...",
    "analysis_summary": "...",
    "error": null
  }
}

補足　LangGraph Studioを起動　Nodeの流れを確認
LangGraph Studio を使う時は 別コンソール で：
　langgraph dev

Chromeで以下のURLを開く
Studio UI:
https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024





















