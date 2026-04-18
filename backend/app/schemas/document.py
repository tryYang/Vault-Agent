from datetime import datetime
from pydantic import BaseModel


class DocumentRead(BaseModel):
    id: int
    title: str
    source_type: str
    file_type: str
    file_path: str
    content_preview: str | None
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}