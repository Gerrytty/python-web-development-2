from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        strict=True,               # disable type coercion
        frozen=True,               # make model immutable (like frozen dataclass)
        populate_by_name=True,     # allow both field name and alias
        extra="forbid",            # raise error on extra fields
        env_file=".env",           # load variables from .env file
        env_file_encoding="utf-8", # .env file encoding
        case_sensitive=False,      # DATABASE_URL == database_url
    )

    db_url: str
    secret_key: str
    debug: bool = False


if __name__ == "__main__":
    pass