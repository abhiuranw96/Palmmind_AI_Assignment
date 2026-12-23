from pypdf import PdfReader
from fastapi import UploadFile, HTTPException
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

async def extract_text(file: UploadFile) -> str:
    filename = file.filename

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="file is missing"
        )

    if filename.endswith(".pdf"):
        reader = PdfReader(file.file)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    elif filename.endswith(".txt"):
        content = await file.read()
        return content.decode("utf-8")

    else:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

def split_text(text: str, choose_strategy: str = "recursive"):

    if choose_strategy == "fixed":

        splitter = CharacterTextSplitter(
            separator=" ",
            chunk_size=500,
            chunk_overlap=50
        )

    elif choose_strategy == "recursive":

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    else:
        raise ValueError("Invalid chunking strategy")

    chunks = splitter.split_text(text)

    return chunks
