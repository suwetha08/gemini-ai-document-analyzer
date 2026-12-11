
import chromadb

# Initialize persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create or access a collection
collection = client.get_or_create_collection(
    name="documents"
)

# Sample documents
documents = [
    "Python is a popular programming language.",
    "Java is an object-oriented programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "ChromaDB is a vector database used in AI applications.",
    "Gemini is Google's generative AI model."
]

# Add documents to the collection
collection.upsert(
    ids=["doc1", "doc2", "doc3", "doc4", "doc5"],
    documents=documents
)

print("Documents stored successfully!")

# Search for relevant documents
query = "What is artificial intelligence?"

results = collection.query(
    query_texts=[query],
    n_results=2
)

# Display results
print("\nSearch Query:", query)
print("\nRelevant Documents:")

for document in results["documents"][0]:
    print("-", document)
