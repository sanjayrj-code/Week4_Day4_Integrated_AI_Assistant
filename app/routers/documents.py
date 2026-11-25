import os
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException, status

from app.services.ingestion import (
    UPLOAD_DIR,
    ingest_document
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("", status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile = File(...)):

    filename = os.path.basename(file.filename or "")
    extension = os.path.splitext(filename)[1].lower()

    # Validate file type
    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=415,
            detail="Only PDF and DOCX files are supported"
        )

    # Create a unique stored filename
    stored_filename = f"{uuid.uuid4()}{extension}"
    file_path = os.path.join(UPLOAD_DIR, stored_filename)

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        with open(file_path, "wb") as uploaded_file:
            uploaded_file.write(content)

        result = ingest_document(file_path, filename)

        return result

    except HTTPException:
        raise

    except Exception as error:
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        await file.close()


@router.get("")
def list_documents():

    from app.services.ingestion import collection

    stored_data = collection.get(
        include=["metadatas"]
    )

    documents = {}

    for metadata in stored_data["metadatas"]:
        document_id = metadata["document_id"]

        if document_id not in documents:
            documents[document_id] = {
                "id": document_id,
                "name": metadata["filename"]
            }

    return list(documents.values())