# app/config.py
import os
from dotenv import load_dotenv

# .env をロード
load_dotenv()

# OpenAI APIキー（環境変数から取得）
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# キーが無いときに明示的なエラーを出す
if not OPENAI_API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY が設定されていません。\n"
        "プロジェクトルートに .env ファイルを作成し、以下の内容を追加してください：\n"
        "OPENAI_API_KEY=sk-xxxxxx"
    )

# TDNET（今は未使用のためダミー値）
TDNET_BASE_URL = "https://www.release.tdnet.info"
