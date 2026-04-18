from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document


def list_documents(db: Session) -> list[Document]:
    stmt = select(Document).order_by(Document.created_at.desc())
    return list(db.scalars(stmt).all())


def create_document(
    db: Session,
    *,
    title: str,
    source_type: str,
    file_type: str,
    file_path: str,
    content_preview: str | None,
    status: str = "uploaded",
) -> Document:
    document = Document(
        title=title,
        source_type=source_type,
        file_type=file_type,
        file_path=file_path,
        content_preview=content_preview,
        status=status,
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    return document