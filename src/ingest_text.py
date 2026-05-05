from vector_store import create_table
from embedder import get_embedding

texts = [
    "Data engineering enables scalable AI pipelines",
    "LanceDB is a fast vector database",
    "Azure OpenAI provides enterprise-grade models"
]

table = create_table()

rows = []
for text in texts:
    rows.append({
        "text": text,
        "vector": get_embedding(text)
    })

table.add(rows)
print("Data ingested!")