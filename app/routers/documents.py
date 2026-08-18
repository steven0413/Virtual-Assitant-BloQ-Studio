from fastapi import APIRouter
from app.schemas.models import DocumentUploadRequest, DocumentResponse, ReviewDecision

router = APIRouter(prefix="/api/v1/documents", tags=["Document Intelligence"])

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(payload: DocumentUploadRequest):
    return {
        "document_id": "doc-uuid-1234",
        "filename": payload.filename,
        "status": "processing",
        "extracted_data": {}
    }

@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(document_id: str):
    return {
        "document_id": document_id,
        "filename": "requerimiento_bloq.pdf",
        "status": "pending_review",
        "extracted_data": {"cliente": "Bloq Studio", "monto": 0.0}
    }

@router.post("/review/{document_id}/approve")
async def approve_document(document_id: str, decision: ReviewDecision):
    return {"status": "approved", "document_id": document_id, "comments": decision.comments}