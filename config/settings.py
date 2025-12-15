@dataclass
class Settings:
    # Telegram
    telegram_bot_token: str = field(default_factory=lambda: os.getenv("TELEGRAM_BOT_TOKEN", ""))

    # AWS Bedrock
    bedrock_model_id: str = field(default_factory=lambda: os.getenv(
        "BEDROCK_MODEL_ID", "anthropic.claude-opus-4-5-20251101"
    ))
    aws_region: str = field(default_factory=lambda: os.getenv("AWS_REGION", "us-west-2"))

    # Memory extraction (use cheaper model)
    memory_extraction_model_id: str = field(default_factory=lambda: os.getenv(
        "MEMORY_EXTRACTION_MODEL_ID", "anthropic.claude-haiku-4-5-20251001"
    ))

    # External services
    elevenlabs_api_key: str = ...
    serper_api_key: str = ...
    jina_api_key: str = ...
    seedream_api_key: str = ...

    # Bot behavior
    allowed_chat_id: int = ...  # Restrict to specific chat

    # Proactive messaging
    proactive_enabled: bool = True
    proactive_quiet_threshold_hours: float = 2.0
    proactive_max_per_day: int = 3
    proactive_active_hours_start: int = 10  # Local time
    proactive_active_hours_end: int = 23

    # Paths
    @property
    def long_term_memory_file(self) -> Path:
        return self.base_dir / "memory.json"