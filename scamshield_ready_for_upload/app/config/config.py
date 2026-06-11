import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    ADMIN_ID = int(os.getenv("ADMIN_ID", 0))
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./agronom.db")
    
    WEBHOOK_HOST = os.getenv("WEBHOOK_HOST", "")
    WEBHOOK_PATH = os.getenv("WEBHOOK_PATH", "/webhook")
    WEBAPP_HOST = os.getenv("WEBAPP_HOST", "0.0.0.0")
    WEBAPP_PORT = int(os.getenv("WEBAPP_PORT", 8000))

    @property
    def webhook_url(self) -> str:
        return f"{self.WEBHOOK_HOST}{self.WEBHOOK_PATH}"

settings = Settings()
