import chainlit as cl
from embedder import get_embedding, chat_completion
from vector_store import get_table


@cl.on_message
async def main(message: cl.Message):
    query = message.content

    # Retrieve relevant chunks from vector store
    table = get_table()
    results = table.search(get_embedding(query)).limit(3).to_list()
    context = "\n".join([r["text"] for r in results])

    # Generate response using retrieved context
    prompt = f"""Answer the question using only the context below.

Context:
{context}

Question: {query}"""

    response = chat_completion(prompt)

    await cl.Message(content=response).send()
