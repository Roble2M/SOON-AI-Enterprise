from datetime import datetime
from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import computed_field

# ----------------------------------------
# Base
# ----------------------------------------

class DocumentBase(BaseModel):

    filename: str
    original_name: str
    file_type: str
    file_size: int
    storage_path: str


# ----------------------------------------
# Create
# ----------------------------------------

class DocumentCreate(DocumentBase):

    pass


# ----------------------------------------
# Update
# ----------------------------------------

class DocumentUpdate(BaseModel):

    status: Optional[str] = None

    model_config = ConfigDict(
        from_attributes=True
    )


# ----------------------------------------
# Response
# ----------------------------------------

class DocumentResponse(DocumentBase):

    id: int
    status: str
    created_at: datetime
    updated_at: datetime

    @computed_field
    @property
    def file_url(self) -> str:
        return self.storage_path.replace(
            "app\\static",
            "/static"
        ).replace(
            "\\",
            "/"
        )

    model_config = ConfigDict(
        from_attributes=True
    )