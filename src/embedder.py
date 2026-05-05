import os
from azure.identity import ClientSecretCredential, get_bearer_token_provider
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from openai import AzureOpenAI

load_dotenv()

_endpoint = os.getenv("AZURE_AI_INFERENCE_ENDPOINT", "")
_oai_api_key = os.getenv("AZURE_OPENAI_API_KEY", "")

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=_endpoint,
    api_key=_oai_api_key,
)

_chat_deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT", "")
_embedding_deployment = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "")

def get_embedding(text):
    response = client.embeddings.create(input=text, model=_embedding_deployment)
    return response.data[0].embedding


def chat_completion(prompt):
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        max_completion_tokens=16384,
        model=_chat_deployment,
    )
    return response.choices[0].message.content