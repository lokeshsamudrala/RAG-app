# Step 1: Load the PDF
# Step 2: Chunk the text
# Step 3: Embed the chunks
# Step 4: Store in Chroma
# Step 5: Query + Retrieve + Generate

import fitz
from openai import OpenAI
from dotenv import load_dotenv
import os 
import chromadb
import anthropic

path = "/Users/lokeshsamudrala/Projects/rag-app/LokeshSamudrala_AISoftwareEngineer_Resume.pdf"

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

def load_pdf(path):
    text = []
    doc = fitz.open(path)
    for page in doc:
        text.append(page.get_text())

    return text

#print(load_pdf(path))

pages = load_pdf(path)

def chunk_text(pages):
    chunks = []
    for page in pages:
        for j in range(0,len(page),200):
            chunk = page[j:j+500]
            chunks.append(chunk)
    
    return chunks

#print(len(chunk_text(pages)))
chunks = chunk_text(pages)

def embed_chunks(chunks):
    embeddings = []

    client = OpenAI(api_key=openai_api_key)
    response = client.embeddings.create(input=chunks,model="text-embedding-3-small")
    
    for item in response.data:
        embeddings.append(item.embedding)
    
    return embeddings

embeddings = embed_chunks(chunks)
#print(len(embeddings))
#print(embeddings)


client = chromadb.Client()

def store_in_chroma(chunks, embeddings):
    IDs = []
    for i in range(0, len(chunks)):
        IDs.append(str(i))
    collection.add(
        ids=IDs,
        documents=chunks,
        embeddings=embeddings
    )

#collection = client.create_collection("my_collection") - Duplicate Data: re-embedding and re-storing every run → need to check if collection already exists
existing = client.list_collections()
collection_names = [c.name for c in existing]

if "my_collection" not in collection_names:
    collection = client.create_collection("my_collection")
    store_in_chroma(chunks, embeddings)
else:
    collection = client.get_collection("my_collection")

store_in_chroma(chunks, embeddings)

def query(question):
    query_chunks = embed_chunks([question])
    results = collection.query(query_embeddings=query_chunks, n_results=3)

    # Extract the retrieved text
    context = "\n\n".join(results["documents"][0])

    # Build the prompt
    prompt = f"""Answer the question based on the context below.

Context:
{context}

Question: {question}"""
    system_prompt = """You are a helpful assistant.
Answer the user's question using only the provided context.
If the answer is not in the context, say 'I don't know'."""

    # Call Claude
    client = anthropic.Anthropic(api_key=anthropic_api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=system_prompt,
        messages=[{"role": "user", "content": prompt}]
    )

    return message.content[0].text

print(query("What is Lokesh's experience?"))


