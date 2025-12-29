"""
Embedder Module
Menggunakan Google Gemini atau OpenAI untuk membuat embeddings
"""
import os
from typing import List
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()


class Embedder:
    """Class untuk membuat embeddings dari text"""
    
    def __init__(self, provider: str = None):
        self.provider = provider or LLM_PROVIDER
        
        if self.provider == "gemini":
            self._init_gemini()
        elif self.provider == "openai":
            self._init_openai()
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def _init_gemini(self):
        """Initialize Gemini embeddings"""
        import google.generativeai as genai
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment")
        
        genai.configure(api_key=api_key)
        self.model = "models/embedding-001"
        print(f"✅ Gemini Embedder initialized")
    
    def _init_openai(self):
        """Initialize OpenAI embeddings"""
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment")
        
        self.client = OpenAI(api_key=api_key)
        self.model = "text-embedding-3-small"
        print(f"✅ OpenAI Embedder initialized")
    
    def embed_text(self, text: str) -> List[float]:
        """Embed single text"""
        if self.provider == "gemini":
            return self._embed_gemini(text)
        elif self.provider == "openai":
            return self._embed_openai(text)
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Embed multiple texts"""
        embeddings = []
        
        for i, text in enumerate(texts):
            if i % 10 == 0:
                print(f"  Embedding {i+1}/{len(texts)}...")
            
            embedding = self.embed_text(text)
            embeddings.append(embedding)
        
        return embeddings
    
    def _embed_gemini(self, text: str) -> List[float]:
        """Embed using Gemini"""
        import google.generativeai as genai
        
        result = genai.embed_content(
            model=self.model,
            content=text,
            task_type="retrieval_document"
        )
        
        return result['embedding']
    
    def _embed_openai(self, text: str) -> List[float]:
        """Embed using OpenAI"""
        response = self.client.embeddings.create(
            model=self.model,
            input=text
        )
        
        return response.data[0].embedding


def test_embedder():
    """Test embedder functionality"""
    embedder = Embedder()
    
    test_text = "Manchester United adalah klub sepak bola dari Inggris"
    embedding = embedder.embed_text(test_text)
    
    print(f"✅ Embedding created successfully")
    print(f"📊 Embedding dimension: {len(embedding)}")
    print(f"🔢 First 5 values: {embedding[:5]}")


if __name__ == "__main__":
    test_embedder()
