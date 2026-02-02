#!/usr/bin/env python3
"""
Load model onto Lemonade Server
"""

import requests
import json
import sys
import time

EMPEROR_URL = "http://192.168.1.33:8000"

def load_model(model_name):
    """Load a model onto the server"""
    print(f"🚀 Loading model: {model_name}")
    print("=" * 60)
    
    try:
        resp = requests.post(
            f"{EMPEROR_URL}/api/v1/load",
            json={
                "model_name": model_name,
                "ctx_size": 8192
            },
            timeout=120
        )
        
        if resp.status_code == 200:
            print(f"✅ Model '{model_name}' loaded successfully!")
            print()
            print(f"Use it via API:")
            print(f"  POST {EMPEROR_URL}/api/v1/chat/completions")
            print(f"  Body: {{'model': '{model_name}', ...}}")
            return True
        else:
            print(f"❌ Failed to load model")
            print(f"   Status: {resp.status_code}")
            print(f"   Response: {resp.text[:200]}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 load_model.py <model_name>")
        print()
        print("Examples:")
        print("  python3 load_model.py Gemma3-4b-it-FLM")
        print("  python3 load_model.py Qwen-2.5-7B-Instruct-NPU")
        sys.exit(1)
    
    model_name = sys.argv[1]
    success = load_model(model_name)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
