import fitz  # PyMuPDF
import faiss
import numpy as np
from langchain.embeddings import OpenAIEmbeddings

# Extract text from PDF
def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# FAISS index helper
class FaissIndex:
    def __init__(self, dim=1536):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.embeddings = OpenAIEmbeddings()  # LangChain OpenAI embeddings
        self.texts = []

    def add(self, text):
        vec = np.array([self.embeddings.embed_query(text)], dtype='float32')
        self.index.add(vec)
        self.texts.append(text)

    def query(self, query_text, k=3):
        vec = np.array([self.embeddings.embed_query(query_text)], dtype='float32')
        D, I = self.index.search(vec, k)
        return [self.texts[i] for i in I[0]]
