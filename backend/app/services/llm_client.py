"""
LLM Client Service
Support untuk Gemini dan OpenAI
"""
import os
from typing import List, Dict, Optional
from app.config import settings


class LLMClient:
    """Client untuk Large Language Model"""
    
    def __init__(self, provider: str = None):
        self.provider = provider or settings.LLM_PROVIDER
        
        if self.provider == "gemini":
            self._init_gemini()
        elif self.provider == "openai":
            self._init_openai()
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")
    
    def _init_gemini(self):
        """Initialize Gemini"""
        import google.generativeai as genai
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        # Using gemini-flash-latest (stable alias for latest flash model)
        self.model = genai.GenerativeModel('gemini-flash-latest')
        # Using embedding-001 (stable embedding model)
        self.embedding_model = "models/embedding-001"
        print("✅ Gemini LLM initialized (gemini-flash-latest)")
    
    def _init_openai(self):
        """Initialize OpenAI"""
        from openai import OpenAI
        
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "gpt-3.5-turbo"
        self.embedding_model = "text-embedding-3-small"
        print("✅ OpenAI LLM initialized")
    
    def generate_response(self, prompt: str, context: Optional[str] = None) -> str:
        """Generate response from LLM"""
        if self.provider == "gemini":
            return self._generate_gemini(prompt, context)
        elif self.provider == "openai":
            return self._generate_openai(prompt, context)
    
    def create_embedding(self, text: str) -> List[float]:
        """Create embedding for text"""
        if self.provider == "gemini":
            return self._embed_gemini(text)
        elif self.provider == "openai":
            return self._embed_openai(text)
    
    def _generate_gemini(self, prompt: str, context: Optional[str] = None) -> str:
        """Generate using Gemini"""
        if context:
            full_prompt = f"{context}\n\n{prompt}"
        else:
            full_prompt = prompt
        
        try:
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            print(f"Error generating with Gemini: {e}")
            return f"Maaf, terjadi kesalahan: {str(e)}"
    
    def _generate_openai(self, prompt: str, context: Optional[str] = None) -> str:
        """Generate using OpenAI"""
        messages = []
        
        if context:
            messages.append({
                "role": "system",
                "content": context
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error generating with OpenAI: {e}")
            return f"Maaf, terjadi kesalahan: {str(e)}"
    
    def _embed_gemini(self, text: str) -> List[float]:
        """Create embedding using Gemini"""
        import google.generativeai as genai
        
        result = genai.embed_content(
            model=self.embedding_model,
            content=text,
            task_type="retrieval_query"
        )
        return result['embedding']
    
    def _embed_openai(self, text: str) -> List[float]:
        """Create embedding using OpenAI"""
        response = self.client.embeddings.create(
            model=self.embedding_model,
            input=text
        )
        return response.data[0].embedding


# Singleton instance
llm_client = LLMClient()
