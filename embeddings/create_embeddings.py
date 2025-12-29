"""
Create Embeddings and Store in ChromaDB
Pipeline lengkap untuk membuat embeddings dan menyimpannya ke vector database
"""
import os
import json
import chromadb
from chromadb.config import Settings
from dotenv import load_dotenv
from embedder import Embedder
from make_chunks import chunk_football_data

load_dotenv()

CHROMA_URL = os.getenv("CHROMA_URL", "http://localhost:8000")
COLLECTION_NAME = "football_knowledge"


def get_chroma_client():
    """Initialize ChromaDB client"""
    try:
        client = chromadb.HttpClient(
            host=CHROMA_URL.replace("http://", "").split(":")[0],
            port=int(CHROMA_URL.split(":")[-1])
        )
        print(f"✅ Connected to ChromaDB at {CHROMA_URL}")
        return client
    except Exception as e:
        print(f"❌ Failed to connect to ChromaDB: {e}")
        print(f"💡 Make sure ChromaDB is running: cd infra && docker-compose up -d")
        raise


def create_or_get_collection(client, collection_name: str):
    """Create or get existing collection"""
    try:
        # Try to get existing collection
        collection = client.get_collection(name=collection_name)
        print(f"📚 Using existing collection: {collection_name}")
        
        # Delete and recreate for fresh start
        print(f"🗑️  Deleting old collection...")
        client.delete_collection(name=collection_name)
        collection = client.create_collection(name=collection_name)
        print(f"✨ Created fresh collection: {collection_name}")
        
    except Exception as e:
        # Create new collection
        collection = client.create_collection(name=collection_name)
        print(f"✨ Created new collection: {collection_name}")
    
    return collection


def load_normalized_data(filepath: str):
    """Load normalized football data"""
    print(f"📖 Loading data from {filepath}...")
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    chunks = data.get("chunks", [])
    print(f"✅ Loaded {len(chunks)} chunks")
    
    return chunks


def create_embeddings_pipeline(input_file: str, collection_name: str = COLLECTION_NAME):
    """
    Main pipeline untuk membuat embeddings dan store ke ChromaDB
    """
    print("🚀 Starting Embeddings Pipeline...\n")
    
    # 1. Load normalized data
    raw_chunks = load_normalized_data(input_file)
    
    # 2. Process chunks (split if too long)
    print("\n🔄 Processing chunks...")
    processed_chunks = chunk_football_data(raw_chunks)
    print(f"✅ Processed {len(processed_chunks)} chunks")
    
    # 3. Initialize embedder
    print("\n🧠 Initializing embedder...")
    embedder = Embedder()
    
    # 4. Connect to ChromaDB
    print("\n🔌 Connecting to ChromaDB...")
    client = get_chroma_client()
    collection = create_or_get_collection(client, collection_name)
    
    # 5. Create embeddings and store
    print(f"\n📊 Creating embeddings for {len(processed_chunks)} chunks...")
    
    batch_size = 50
    total_batches = (len(processed_chunks) + batch_size - 1) // batch_size
    
    for batch_idx in range(0, len(processed_chunks), batch_size):
        batch_chunks = processed_chunks[batch_idx:batch_idx + batch_size]
        current_batch = batch_idx // batch_size + 1
        
        print(f"\n📦 Processing batch {current_batch}/{total_batches}")
        
        # Extract texts for embedding
        texts = [chunk["text"] for chunk in batch_chunks]
        
        # Create embeddings
        print(f"  🧠 Creating embeddings...")
        embeddings = embedder.embed_batch(texts)
        
        # Prepare metadata
        metadatas = []
        ids = []
        
        for i, chunk in enumerate(batch_chunks):
            chunk_id = f"{chunk['type']}_{batch_idx + i}"
            ids.append(chunk_id)
            
            metadata = {
                "type": chunk.get("type", "unknown"),
                "league": chunk.get("league", ""),
                "team": chunk.get("team", ""),
                "player": chunk.get("player", ""),
                "chunk_index": chunk.get("chunk_index", 0),
                "total_chunks": chunk.get("total_chunks", 1),
            }
            
            # Add custom metadata
            if "metadata" in chunk:
                for key, value in chunk["metadata"].items():
                    if isinstance(value, (str, int, float, bool)):
                        metadata[f"custom_{key}"] = value
            
            metadatas.append(metadata)
        
        # Add to ChromaDB
        print(f"  💾 Storing in ChromaDB...")
        collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"  ✅ Batch {current_batch} completed")
    
    # 6. Verify
    print("\n🔍 Verifying collection...")
    count = collection.count()
    print(f"✅ Total documents in collection: {count}")
    
    print("\n🎉 Embeddings pipeline completed successfully!")
    return collection


def test_retrieval(collection, query: str = "Siapa top scorer Premier League?"):
    """Test retrieval dari ChromaDB"""
    print(f"\n🧪 Testing retrieval with query: '{query}'")
    
    embedder = Embedder()
    query_embedding = embedder.embed_text(query)
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )
    
    print("\n📋 Top 3 Results:")
    for i, (doc, metadata) in enumerate(zip(results['documents'][0], results['metadatas'][0])):
        print(f"\n{i+1}. Type: {metadata.get('type')}")
        print(f"   League: {metadata.get('league')}")
        print(f"   Text: {doc[:200]}...")


def main():
    """Main function"""
    import sys
    
    # Default input file
    input_file = "data/normalized/football_chunks.json"
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file not found: {input_file}")
        print(f"💡 Please run the ingestion pipeline first:")
        print(f"   python ingest/fetch_football.py")
        print(f"   python ingest/normalize.py")
        return
    
    # Run pipeline
    collection = create_embeddings_pipeline(input_file)
    
    # Test retrieval
    test_retrieval(collection)


if __name__ == "__main__":
    main()
