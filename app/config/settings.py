import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

@dataclass(frozen=True)
class Settings:
    mongo_uri: str
    db_name: str
    email: str
    passcode: str
    api_key: str
    cors_origins: tuple[str, ...]


settings = Settings(
    mongo_uri=os.getenv("MONGO_URL", ""),
    db_name=os.getenv("DB_NAME", "userform_db"),
    email=os.getenv("EMAIL", ""),
    passcode=os.getenv("PASSCODE", ""),
    api_key=os.getenv("API_KEY", ""),
    cors_origins=tuple(
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
        if origin.strip()
    ),
)
