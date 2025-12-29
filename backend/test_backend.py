#!/usr/bin/env python3
"""
Test Backend Services
Script untuk testing komponen backend
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.config import settings
from app.logger import logger


def test_configuration():
    """Test configuration"""
    print("\n🔧 Testing Configuration...")
    try:
        settings.validate()
        print("✅ Configuration valid")
        print(f"   LLM Provider: {settings.LLM_PROVIDER}")
        print(f"   ChromaDB URL: {settings.CHROMA_URL}")
        print(f"   Debug Mode: {settings.DEBUG}")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False


def test_llm_client():
    """Test LLM client"""
    print("\n🤖 Testing LLM Client...")
    try:
        from app.services.llm_client import llm_client
        
        # Test embedding
        test_text = "Manchester United adalah klub sepak bola dari Inggris"
        embedding = llm_client.create_embedding(test_text)
        
        print(f"✅ LLM Client initialized ({llm_client.provider})")
        print(f"   Embedding dimension: {len(embedding)}")
        
        # Test generation
        response = llm_client.generate_response("Halo, apa kabar?")
        print(f"   Generation test: {response[:100]}...")
        
        return True
    except Exception as e:
        print(f"❌ LLM Client error: {e}")
        return False


def test_chromadb():
    """Test ChromaDB connection"""
    print("\n💾 Testing ChromaDB...")
    try:
        from app.services.retriever import retriever
        
        stats = retriever.get_collection_stats()
        
        if "error" in stats:
            print(f"❌ ChromaDB error: {stats['error']}")
            print("   Make sure ChromaDB is running: cd infra && docker-compose up -d")
            return False
        
        print(f"✅ ChromaDB connected")
        print(f"   Collection: {stats.get('collection_name')}")
        print(f"   Documents: {stats.get('total_documents', 0)}")
        
        if stats.get('total_documents', 0) == 0:
            print("   ⚠️  No documents found. Run embeddings pipeline:")
            print("      python embeddings/create_embeddings.py")
        
        return True
    except Exception as e:
        print(f"❌ ChromaDB error: {e}")
        return False


def test_football_api():
    """Test Football API client"""
    print("\n⚽ Testing Football API...")
    try:
        from app.services.football_api import football_api
        
        # Test with a simple request
        result = football_api.get_standings(39, 2024)  # Premier League
        
        if result and "response" in result:
            print(f"✅ Football API connected")
            print(f"   API calls remaining: {result.get('results', 'N/A')}")
            return True
        else:
            print(f"⚠️  Football API response empty")
            print(f"   Check API key and rate limits")
            return False
    except Exception as e:
        print(f"❌ Football API error: {e}")
        return False


def test_rag_pipeline():
    """Test complete RAG pipeline"""
    print("\n🔍 Testing RAG Pipeline...")
    try:
        from app.services.retriever import retriever
        
        # Test retrieval
        query = "Siapa top scorer Premier League?"
        docs = retriever.retrieve(query, n_results=3)
        
        if docs:
            print(f"✅ RAG Pipeline working")
            print(f"   Retrieved {len(docs)} documents")
            print(f"   Top relevance: {docs[0].get('relevance_score', 0):.2f}")
            return True
        else:
            print(f"⚠️  No documents retrieved")
            print(f"   Make sure embeddings are created")
            return False
    except Exception as e:
        print(f"❌ RAG Pipeline error: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 European Football AI Chatbot - Backend Tests")
    print("=" * 60)
    
    results = {
        "Configuration": test_configuration(),
        "LLM Client": test_llm_client(),
        "ChromaDB": test_chromadb(),
        "Football API": test_football_api(),
        "RAG Pipeline": test_rag_pipeline(),
    }
    
    print("\n" + "=" * 60)
    print("📊 Test Results Summary")
    print("=" * 60)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20s} {status}")
    
    total = len(results)
    passed = sum(results.values())
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Backend is ready.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
