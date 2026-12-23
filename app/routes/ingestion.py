import uuid
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.document_services import extract_text, split_text
from app.services.embedding_services import generate_embeddings
from app.services.vector_services import store_vectors
from app.database.db import SessionLocal
from app.database.models import Document


router = APIRouter()


@router.post("/ingest")
async def ingest_document(file: UploadFile = File(...),chunking_strategy: str = Form("recursive")):

    # checking if the file is provided and has a valid filename
    if not file.filename.lower():
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    if not file.filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    try:

        # Extracting text from the uploaded document
        text = await extract_text(file)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No text found in the uploaded document"
            )

        # Spliting into chunks
        try:
            chunks = split_text(text, chunking_strategy)
        except ValueError as e:
            raise HTTPException(
                status_code=400,
                detail=str(e)
            )

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No chunks generated from document"
            )

        # Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Generate unique document ID
        document_id = str(uuid.uuid4())

        # Store vectors in Pinecone
        store_vectors(
            chunks=chunks,
            embeddings=embeddings,
            document_name=file.filename,
            document_id=document_id
        )

        # Save metadata in SQLite
        db = SessionLocal()

        try:
            document = Document(
                document_name=file.filename.lower(),
                total_chunks=len(chunks),
                chunking_strategy=chunking_strategy
            )

            db.add(document)
            db.commit()

        except Exception:
            db.rollback()
            raise

        finally:
            db.close()

        #  Return response
        return {
            "message": "Document uploaded successfully",
            "document_id": document_id,
            "document_name": file.filename.lower(),
            "chunking_strategy": chunking_strategy,
            "total_chunks": len(chunks),
            "embeddings_generated": len(embeddings)
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Document ingestion failed: {str(e)}"
        )

    finally:
        await file.close()
