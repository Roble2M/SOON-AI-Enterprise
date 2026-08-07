class AIError(Exception):
    """Base class for all AI-related exceptions."""
    pass


class AIConfigurationError(AIError):
    """Invalid or missing AI configuration."""
    pass


class AIProviderError(AIError):
    """Provider communication failed."""
    pass


class InvalidAPIKeyError(AIProviderError):
    """Invalid API key."""
    pass


class RateLimitExceededError(AIProviderError):
    """Provider rate limit exceeded."""
    pass


class ContextTooLargeError(AIProviderError):
    """Prompt exceeds model context window."""
    pass


class ProviderUnavailableError(AIProviderError):
    """Provider unavailable."""
    pass


class ModelNotSupportedError(AIProviderError):
    """Unsupported AI model."""
    pass


class AIConnectionTimeoutError(AIProviderError):
    """Connection timed out."""
    pass