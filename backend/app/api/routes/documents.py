from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.config import settings
from app.schemas.document import DocumentRead
from app.services.document_service import create_document, list_documents

router = APIRouter(prefix="/documents", tags=["documents"])

ALLOWED_EXTENSIONS = {".md", ".markdown", ".txt", ".pdf"}


@router.get("", response_model=list[DocumentRead])
def get_documents(db: Session = Depends(get_db)):
    return list_documents(db)


@router.post("/upload", response_model=DocumentRead)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="文件名不能为空")

    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="不支持的文件类型")

    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    saved_name = f"{uuid4().hex}{ext}"
    saved_path = upload_dir / saved_name

    content = await file.read()
    saved_path.write_bytes(content)

    preview = None
    if ext in {".md", ".markdown", ".txt"}:
        preview = content.decode("utf-8", errors="ignore")[:500]

    document = create_document(
        db,
        title=Path(file.filename).stem,
        source_type="upload",
        file_type=ext.lstrip("."),
        file_path=str(saved_path),
        content_preview=preview,
        status="uploaded",
    )
    return document