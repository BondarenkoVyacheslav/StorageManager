from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "mysql://root:password@localhost:3306/mydb"
    
    # API
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Storage Manager API"
    
    # CORS
    BACKEND_CORS_ORIGINS: list[str] = ["*"]

    class Config:
        env_file = ".env"


settings = Settings()
