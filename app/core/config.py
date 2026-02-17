from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_url: str = "sqlite+aiosqlite://./signsphotos.db.sqlite3"


settings = Settings()
