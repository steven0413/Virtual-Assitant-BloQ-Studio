from pydantic import BaseModel
from typing import Optional

class WebhookMessage(BaseModel):
    sender_phone: str
    message_text: str

class DocumentUploadRequest(BaseModel):
    filename: str
    file_type: str

class DocumentResponse(BaseModel):
    document_id: str
    filename: str
    status: str
    extracted_data: Optional[dict] = None

class ReviewDecision(BaseModel):
    approved: bool
    comments: Optional[str] = None