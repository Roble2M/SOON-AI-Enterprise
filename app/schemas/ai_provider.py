from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict


# ---------------------------------------------------------
# Base Schema
# ---------------------------------------------------------

class AIProviderBase(BaseModel):
    name: str
    provider_key: str
    description: Optional[str] = None

    api_base: Optional[str] = None
    default_model: Optional[str] = None

    supports_chat: bool = True
    supports_embeddings: bool = True
    supports_streaming: bool = True

    priority: int = 1
    enabled: bool = True

# ---------------------------------------------------------
# Create
# ---------------------------------------------------------

class AIProviderCreate(AIProviderBase):
   
    api_key: str

# ---------------------------------------------------------
# Update
# ---------------------------------------------------------

class AIProviderUpdate(BaseModel):

    name: Optional[str] = None
    provider_key: Optional[str] = None

    api_key: Optional[str] = None

    description: Optional[str] = None
    api_base: Optional[str] = None
    default_model: Optional[str] = None

    supports_chat: Optional[bool] = None
    supports_embeddings: Optional[bool] = None
    supports_streaming: Optional[bool] = None

    priority: Optional[int] = None
    enabled: Optional[bool] = None

# ---------------------------------------------------------
# Response
# ---------------------------------------------------------

class AIProviderRead(AIProviderBase):

    id: str

    api_key: str | None = None

    model_config = ConfigDict(
        from_attributes=True
    )