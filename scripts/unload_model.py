#!/usr/bin/env python3
"""
Unload model from Lemonade Server
"""

import requests
import sys

EMPEROR_URL = "http://192.168.1.33:8000"

def unload_model(model_name):
    """Unload a model from the server"""
    print(f"🗑️  Unloading model: {model_name}")
    print("=" * 60)
    
    try:
        resp = requests.post(
            f"{EMPEROR_URL}/api/v1/unload",
            json={"model_name": model_name},
            timeout=30
        )
        
        if resp.status_code == 200:
            print(f"✅ Model '{model_name}' unloaded successfully!")
            print("   Memory freed up.")
            return True
        else:
            print(f"⚠️  Model might not have been loaded")
            print(f"   Status: {resp.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 unload_model.py <model_name>")
        print()
        print("Examples:")
        print("  python3 unload_model.py Qwen2.5-Coder-32B-Instruct-GGUF")
        print("  python3 unload_model.py Cogito-v2-llama-109B-MoE-GGUF")
        sys.exit(1)
    
    model_name = sys.argv[1]
    success = unload_model(model_name)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
