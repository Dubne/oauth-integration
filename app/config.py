from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    client_id : str 
    client_secret : str | None = None
    authorization_url : str
    token_url : str
    redirect_uri : str
    scoped : list[str]
    timeout : int = 10
    base_api_url : str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )
    
settings = Settings()