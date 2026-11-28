from pydantic_settings import BaseSettings, SettingsConfigDict


class Theme(BaseSettings):
    light_primary: str = "#EA580C"
    light_accent: str = "#0284C7"
    light_secondary: str = "#E11D48"
    light_success: str = "#16A34A"
    light_info: str = "#2563EB"
    light_warning: str = "#D97706"
    light_error: str = "#DC2626"

    dark_primary: str = "#FB923C"
    dark_accent: str = "#38BDF8"
    dark_secondary: str = "#FB7185"
    dark_success: str = "#4ADE80"
    dark_info: str = "#60A5FA"
    dark_warning: str = "#FBBF24"
    dark_error: str = "#F87171"
    model_config = SettingsConfigDict(env_prefix="theme_", extra="allow")
