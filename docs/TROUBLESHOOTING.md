# Troubleshooting Guide - European Football AI Chatbot

## Masalah: Error 404 Model Not Found (Gemini)

### Penyebab
- API key Gemini sudah kadaluarsa atau terbatas
- Quota API sudah habis
- Model tidak tersedia di region Anda

### Solusi 1: Dapatkan API Key Gemini Baru (GRATIS!)

1. **Buka Google AI Studio**:
   ```
   https://makersuite.google.com/app/apikey
   ```

2. **Klik "Get API Key"** atau "Create API Key"

3. **Copy API Key** yang baru

4. **Update file `.env`** di root project:
   ```env
   GEMINI_API_KEY=your_new_api_key_here
   ```

5. **Restart backend**:
   ```bash
   # Stop backend (Ctrl+C di terminal backend)
   cd backend
   source ../venv/bin/activate
   python run.py
   ```

### Solusi 2: Gunakan OpenAI sebagai Alternatif

Jika Gemini tidak berfungsi, gunakan OpenAI GPT:

1. **Dapatkan OpenAI API Key**:
   ```
   https://platform.openai.com/api-keys
   ```
   ⚠️ OpenAI BERBAYAR (perlu top-up minimal $5)

2. **Update `.env`**:
   ```env
   LLM_PROVIDER=openai
   OPENAI_API_KEY=sk-your_openai_key_here
   ```

3. **Restart backend**

### Solusi 3: Test Mode (Tanpa AI)

Untuk development/testing tanpa API key:

1. **Buat mock response** di `backend/app/services/llm_client.py`:
   ```python
   def _generate_gemini(self, prompt: str, context: Optional[str] = None) -> str:
       """Generate using Gemini"""
       # Mock response for testing
       return f"Mock response untuk: {prompt [:100]}... (Backend working, tapi butuh API key valid)"
   ```

## Cara Cek API Key Valid

Test API key Gemini via curl:

```bash
curl -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=YOUR_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"contents":[{"parts":[{"text":"Hello"}]}]}'
```

Jika berhasil, akan return JSON dengan response. Jika error 404/403, API key tidak valid.

## Status Saat Ini

✅ Frontend: **Berjalan sempurna** di http://localhost:5173
✅ Backend: **Berjalan** di http://localhost:8080
❌ Gemini API: **Quota exceeded atau model tidak tersedia**
✅ ChromaDB: **Terhubung**

## Next Steps

**Pilihan terbaik:**
1. Gunakan API key Gemini yang baru (GRATIS, unlimited untuk free tier)
2. Atau gunakan OpenAI (berbayar tapi lebih stabil)

## Contact & Support

Jika masih ada masalah, cek:
- https://ai.google.dev/gemini-api/docs/quickstart
- https://ai.google.dev/gemini-api/docs/rate-limits
