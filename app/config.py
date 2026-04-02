import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.minimaxi.com/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "MiniMax-M2.5-highspeed")

if not OPENAI_API_KEY:
    raise ValueError("未读取到 OPENAI_API_KEY，请检查 .env 文件配置。")