# app/studio_entry.py
"""
LangGraph Studio が読み込む用のエントリポイント。

例えば Studio 起動時の設定で
`python_module = "app.studio_entry"`
のように指定して、このファイル内の `graph` を参照させるイメージ。
"""

from app.graph import graph_app

# Studio から参照しやすいよう、名前を `graph` にしておく
graph = graph_app
