#!/usr/bin/env python3
"""
Test script to list available Gemini models
"""
import os
import sys
from dotenv import load_dotenv

# Load .env from parent directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

import google.generativeai as genai

# Configure with API key
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("❌ GEMINI_API_KEY not found in .env file!")
    sys.exit(1)

print(f"✅ API Key found: {api_key[:10]}...{api_key[-5:]}")
genai.configure(api_key=api_key)

try:
    print("\n📋 Available Gemini models that support generateContent:\n")
    models = genai.list_models()
    found = False
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f"  ✓ {model.name}")
            found = True
    
    if not found:
        print("  ❌ No models found with generateContent support")
    
    # Test with a model
    print("\n🧪 Testing gemini-1.5-flash...")
    test_model = genai.GenerativeModel('gemini-1.5-flash')
    response = test_model.generate_content("Say 'Hello, I am working!' in one sentence")
    print(f"✅ Response: {response.text}")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
