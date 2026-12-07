from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    database_url: str = "sqlite:///./edu_ai.db"
    jwt_secret: str = " 12345678999099"
    jwt_expire_minutes: int = 10080
    openai_api_key: str = ""
    ai_model: str = "gpt-4.1-mini"
    frontend_origin: str = "C:\Users\Hp\Desktop"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
settings = Settings()
