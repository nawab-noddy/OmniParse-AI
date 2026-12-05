from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.api.schemas import DocumentUploadResponse
from src.core.database import get_db
from src.models.document import Document, DocumentStatus
from src.services.storage import StorageLocalService
from src.tasks.document_tasks import process_document_task

router = APIRouter(prefix="/documents", tags=["documents"])
storage_service = StorageLocalService()


@router.post(
    "/upload",
    response_model=DocumentUploadResponse,
    status_code=status.HTTP_201_CREATED,
)
def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> Document:
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Filename is missing",
        )

    storage_path, file_size, file_hash = storage_service.save_stream(
        file.file, file.filename
    )

    existing = db.execute(
        select(Document).where(Document.file_hash == file_hash)
    ).scalar_one_or_none()
    if existing is not None:
        return existing

    doc = Document(
        filename=file.filename,
        content_type=file.content_type or "application/octet-stream",
        file_size_bytes=file_size,
        file_hash=file_hash,
        storage_path=storage_path,
        status=DocumentStatus.PENDING,
    )

    db.add(doc)
    db.commit()
    db.refresh(doc)

    # Enqueue background task only for newly created documents
    process_document_task.delay(str(doc.id))
    return doc