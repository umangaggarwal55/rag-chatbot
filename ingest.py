import os
from io import BytesIO

import requests
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
from pinecone import Pinecone

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

PDF_URL = "https://konverge.ai/pdf/Ebook-Agentic-AI.pdf"
# PDF_URL = "E:\rag-chatbot\pdf\Ebook-Agentic-AI.pdf"

PINECORN_INDEX_NAME = "rag-chatbot"
NAMESPACE = "docs"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

response = requests.get(PDF_URL, timeout=60)
response.raise_for_status()
reader = PdfReader(BytesIO(response.content))


full_text = ""
for page in reader.pages:
    full_text += "\n " + (page.extract_text() or "")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)
chunks = splitter.split_text(full_text)

# embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

pc= Pinecone(api_key=PINECONE_API_KEY)

if not pc.has_index(PINECORN_INDEX_NAME):
    pc.create_index_for_model(
        name=PINECORN_INDEX_NAME,
        cloud="aws",
        region="us-east-1",
        embed={
            "model": "llama-text-embed-v2",
            "field_map": {"text": "content"},
        },
    )

index = pc.Index(PINECORN_INDEX_NAME)

records = [
    {"_id": f"chunk-{i}", "content": chunks[i]}
    for i in range(len(chunks))
]

index.upsert_records(namespace=NAMESPACE, records=records)

print("Done. Ingestion complete.")