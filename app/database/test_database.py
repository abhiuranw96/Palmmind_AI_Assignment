from app.database.db import create_tables, SessionLocal
from app.database.models import Document

# Create tables
create_tables()

# Create database session
db = SessionLocal()

# Insert sample document
document = Document(
    document_name="company_policy_manual.pdf",
    total_chunks=25,
    chunking_strategy="recursive"
)

db.add(document)
db.commit()

print("Document metadata saved successfully!")

db.close()
