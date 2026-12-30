"""Runtime-only configuration for the independent local plugin."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="BASKETBALL_", env_file=None, case_sensitive=False)

    workflow_root: str = "analysis_outputs/workflow"
    media_root: str = ""
    handoff_url: str = ""
    handoff_environment: str = ""
    handoff_token: str = Field(default="", repr=False, exclude=True)
