from pydantic import BaseModel


class SummaryResponse(BaseModel):
    success: bool = True
    summary: str