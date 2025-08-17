from sqlalchemy import Column, Integer, String, Text
from .db import Base

class PDFDocument(Base):
    __tablename__ = "pdf_documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), unique=True, index=True)
    content = Column(Text)  # Extracted text from PDF
