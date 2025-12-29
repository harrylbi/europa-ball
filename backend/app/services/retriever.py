"""
Retriever Service
RAG (Retrieval Augmented Generation) implementation using ChromaDB
"""
import chromadb
from typing import List, Dict, Optional
from app.config import settings
from app.services.llm_client import llm_client


class Retriever:
    """RAG Retriever using ChromaDB"""
    
    def __init__(self):
        self.client = None
        self.collection = None
        self._connect()
    
    def _connect(self):
        """Connect to ChromaDB"""
        try:
            host = settings.CHROMA_URL.replace("http://", "").split(":")[0]
            port = int(settings.CHROMA_URL.split(":")[-1])
            
            print(f"🔌 Connecting to ChromaDB at {host}:{port}...")
            self.client = chromadb.HttpClient(host=host, port=port)
            
            # Heartbeat check
            try:
                self.client.heartbeat()
            except Exception as e:
                print(f"⚠️ ChromaDB heartbeat failed: {e}")
            
            # Use get_or_create_collection instead of get_collection
            self.collection = self.client.get_or_create_collection(
                name=settings.CHROMA_COLLECTION
            )
            print(f"✅ Connected to ChromaDB collection: {settings.CHROMA_COLLECTION}")
        except Exception as e:
            print(f"❌ Failed to connect to ChromaDB: {e}")
            print(f"💡 Make sure ChromaDB is running (docker-compose up -d)")
            self.client = None
            self.collection = None
    
    def retrieve(
        self,
        query: str,
        n_results: int = None,
        filters: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Retrieve relevant documents from ChromaDB
        
        Args:
            query: User query
            n_results: Number of results to return
            filters: Metadata filters (e.g., {"league": "Premier League"})
        
        Returns:
            List of retrieved documents with metadata
        """
        if not self.collection:
            print("⚠️ ChromaDB not connected, returning empty results")
            return []
        
        n_results = n_results or settings.RAG_TOP_K
        
        try:
            # Create query embedding
            query_embedding = llm_client.create_embedding(query)
            
            # Query ChromaDB
            where_filter = filters if filters else None
            
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where_filter
            )
            
            # Format results
            retrieved_docs = []
            
            if results and results['documents'] and len(results['documents']) > 0:
                for i, doc in enumerate(results['documents'][0]):
                    metadata = results['metadatas'][0][i] if results['metadatas'] else {}
                    distance = results['distances'][0][i] if results['distances'] else 0
                    
                    retrieved_docs.append({
                        "text": doc,
                        "metadata": metadata,
                        "distance": distance,
                        "relevance_score": 1 - distance  # Convert distance to similarity
                    })
            
            return retrieved_docs
            
        except Exception as e:
            print(f"Error during retrieval: {e}")
            return []
    
    def retrieve_with_filters(
        self,
        query: str,
        league: Optional[str] = None,
        team: Optional[str] = None,
        doc_type: Optional[str] = None,
        n_results: int = None
    ) -> List[Dict]:
        """
        Retrieve with specific filters
        
        Args:
            query: User query
            league: Filter by league name
            team: Filter by team name
            doc_type: Filter by document type (standing, fixture, player_stats)
            n_results: Number of results
        
        Returns:
            List of retrieved documents
        """
        filters = {}
        
        if league:
            filters["league"] = league
        
        if team:
            filters["team"] = team
        
        if doc_type:
            filters["type"] = doc_type
        
        return self.retrieve(query, n_results, filters if filters else None)
    
    def format_context(self, retrieved_docs: List[Dict]) -> str:
        """
        Format retrieved documents into context string for LLM
        
        Args:
            retrieved_docs: List of retrieved documents
        
        Returns:
            Formatted context string
        """
        if not retrieved_docs:
            return "Tidak ada informasi yang relevan ditemukan."
        
        context_parts = ["Informasi yang relevan dari database:\n"]
        
        for i, doc in enumerate(retrieved_docs, 1):
            metadata = doc.get("metadata", {})
            text = doc.get("text", "")
            relevance = doc.get("relevance_score", 0)
            
            context_parts.append(f"\n[Sumber {i}]")
            context_parts.append(f"Tipe: {metadata.get('type', 'unknown')}")
            context_parts.append(f"Liga: {metadata.get('league', 'N/A')}")
            context_parts.append(f"Relevansi: {relevance:.2f}")
            context_parts.append(f"Konten:\n{text}")
            context_parts.append("-" * 50)
        
        return "\n".join(context_parts)
    
    def get_collection_stats(self) -> Dict:
        """Get statistics about the collection"""
        if not self.collection:
            return {"error": "Not connected to ChromaDB"}
        
        try:
            count = self.collection.count()
            return {
                "total_documents": count,
                "collection_name": settings.CHROMA_COLLECTION,
                "status": "connected"
            }
        except Exception as e:
            return {"error": str(e)}


# Singleton instance
retriever = Retriever()
