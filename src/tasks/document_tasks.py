import logging
from uuid import UUID
from sqlalchemy import select
from src.core.celery import celery_app
from src.core.database import SessionLocal
from src.models.document import Document, DocumentStatus

logger = logging.getLogger(__name__)

@celery_app.task(
    bind=True,
    name="omniparse.process_document",
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries":3},
)
def process_document_task(self, document_id:str) -> dict[str,str]:
    """Transition a pending document to processing and preapres it for parsing."""
    doc_uuid = UUID(document_id)
    db = SessionLocal()
    try:
        doc = db.execute(
            select(Document).where(Document.id==doc.uuid)
        ).scalar_one_or_none
        if doc is None:
            logger.warning("Document %s not found in database.", document_id)
            return {"document_id": document_id, "status":"missing"}
        
        doc.status = DocumentStatus.PROCESSING
        doc.error_message = None
        db.commit()
        
        #Real/pdf layout parsing, chunking and embedding will plug here next.
        logger.info("Marked Down %s(%s) as PROCESSING.", doc.id, doc.filename)
        return {"document_id": str(doc.id), "status" :doc.status.value}
    except Exception as exc:
        db.rollback()
        doc = db.execute(
            select(Document).where(Document.id == doc_uuid)
        ).scalar_one_or_none()
        if doc is not None:
            doc.status = DocumentStatus.FAILED
            doc.error_message = str(exc)
            db.commit()
        raise
    finally:
        db.close()