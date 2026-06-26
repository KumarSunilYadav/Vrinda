import os
import fitz  # PyMuPDF
import docx
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class DocumentProcessor:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.chunks = []

    def extract_text(self, path: str) -> str:
        ext = path.rsplit(".", 1)[-1].lower()
        if ext == "pdf":
            return self._extract_pdf(path)
        elif ext == "docx":
            return self._extract_docx(path)
        elif ext == "txt":
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        return ""

    def _extract_pdf(self, path: str) -> str:
        text = ""
        with fitz.open(path) as doc:
            for page in doc:
                text += page.get_text()
        return text

    def _extract_docx(self, path: str) -> str:
        doc = docx.Document(path)
        return "\n".join([para.text for para in doc.paragraphs])

    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50):
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i: i + chunk_size])
            if chunk:
                chunks.append(chunk)
        return chunks

    def build_index(self, chunks: list):
        embeddings = self.model.encode(chunks, show_progress_bar=False)
        embeddings = np.array(embeddings).astype("float32")
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(embeddings)
        self.chunks = chunks

    def search(self, query: str, top_k: int = 3):
        if self.index is None or not self.chunks:
            return []
        q_emb = self.model.encode([query]).astype("float32")
        _, indices = self.index.search(q_emb, top_k)
        return [self.chunks[i] for i in indices[0] if i < len(self.chunks)]

    def process(self, path: str) -> dict:
        text = self.extract_text(path)
        chunks = self.chunk_text(text)
        self.build_index(chunks)
        return {"chunks": len(chunks), "characters": len(text)}
