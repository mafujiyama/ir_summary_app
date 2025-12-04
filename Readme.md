------------------ IR要約エージェント ------------------
# IR LangGraph TDnet

日本株の TDnet 開示情報（決算短信・適時開示） を自動取得し、
PDF を解析して LLM が IR 要約を生成する PoC アプリです。
LangGraph による Node ベースパイプライン
FastAPI による REST API
Docker デプロイ
LLM による一次分析・要約生成
TDnet RSS → PDF → テキスト抽出 → AI 要約が全自動で完結

🚀 アーキテクチャ概要

flowchart TD

    A[FastAPI /ir-report<br>company を受け取る] --> B[LangGraph<br>StateGraph]
    B --> C[fetch_tdnet<br>TDnet RSS 取得<br>PDF URL 抽出]
    C --> D[extract_pdf<br>PDF ダウンロード<br>テキスト抽出]
    D --> E[analyze_financials<br>LLM による一次分析]
    E --> F[summarize<br>要約生成]
    F --> G[API Response<br>summary + debug_state]

🔧 ノード構成と処理フロー
stateDiagram-v2
    [*] --> fetch_tdnet : company 名

    fetch_tdnet --> extract_pdf : tdnet_urls[]
    fetch_tdnet --> extract_pdf : error?（継続）

    extract_pdf --> analyze_financials : pdf_texts[]
    extract_pdf --> analyze_financials : error?（継続）

    analyze_financials --> summarize : analysis_raw
    summarize --> END : analysis_summary

📡 シーケンス図（処理の流れ）
sequenceDiagram
    participant U as User
    participant API as FastAPI (/ir-report)
    participant LG as LangGraph<br/>StateGraph
    participant N1 as fetch_tdnet
    participant N2 as extract_pdf
    participant N3 as analyze_financials
    participant N4 as summarize

    U ->> API: POST /ir-report {company}
    API ->> LG: invoke(initial_state)

    LG ->> N1: run fetch_tdnet
    N1 -->> LG: tdnet_urls / error

    LG ->> N2: run extract_pdf
    N2 -->> LG: pdf_texts / error

    LG ->> N3: run analyze_financials
    N3 -->> LG: analysis_raw

    LG ->> N4: run summarize
    N4 -->> LG: analysis_summary

    LG -->> API: final state
    API -->> U: summary + debug_state


## セットアップ

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-xxxx  # 必要に応じて
uvicorn app.api:api --reload
```


🧱 ディレクトリ構成
ir_summary_app/
├── app/
│   ├── config.py              # API Key・環境変数
│   ├── state.py               # LangGraph State（アプリ全体の共有状態）
│   ├── graph.py               # StateGraph 定義
│   ├── api.py                 # FastAPI エンドポイント (/ir-report)
│   ├── studio_entry.py        # LangGraph Studio 用
│   └── nodes/                 # 各処理ノード
│       ├── fetch_tdnet.py
│       ├── extract_pdf.py
│       ├── analyze_financials.py
│       └── summarize.py
├── requirements.txt
├── Dockerfile
└── README.md

🔳実行手順　（SwaggerでIR要約を試す）※mac版<br>
１. Dockerイメージをビルド<br>
cd ~/Desktop/ir_summary_app
docker build -t ir_summary_app .
　成功すると表示される→ naming to docker.io/library/ir_summary_app:latest
<br>
２. Dockerコンテナを起動(FastAPIを起動)<br>
※xxxxxxxxxxにはOPENAI_API_KEYを設定
docker run --rm -p 8000:8000 \
  -e OPENAI_API_KEY=sk-xxxxxxxxxx \
  ir_summary_app
 成功すると表示される→ INFO:     Uvicorn running on http://0.0.0.0:8000
<br>
３. Swagger UIを開く
  http://localhost:8000/docs
<br>
４. IR要約を試す
　Swagger の画面で：
　・POST /ir-report をクリック
　・Try it out を押す
　・リクエストボディを入力：↓例
{
  "company": "トヨタ自動車"
}
　・Executeを押下
<br>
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
<br>
補足　LangGraph Studioを起動　Nodeの流れを確認
LangGraph Studio を使う時は 別コンソール で：
　langgraph dev
<br>
Chromeで以下のURLを開く
Studio UI:
https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024





