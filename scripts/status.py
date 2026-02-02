#!/usr/bin/env python3
"""
Lemonade Server Status Checker
Quick overview of server health and loaded models
"""

import requests
import json
import sys

EMPEROR_URL = "http://192.168.1.33:8000"

def get_status():
    """Get Lemonade Server status"""
    try:
        resp = requests.get(f"{EMPEROR_URL}/api/v1/health", timeout=5)
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception as e:
        return {"error": str(e)}

def format_status(data):
    """Format status for display"""
    if "error" in data:
        print(f"❌ Error: {data['error']}")
        return
    
    print("🍋 LEMONADE SERVER STATUS")
    print("=" * 60)
    print(f"Status: {'✅ Online' if data.get('status') == 'ok' else '❌ Offline'}")
    print(f"Version: {data.get('version', 'Unknown')}")
    print()
    
    # Current model
    current = data.get('model_loaded', 'None')
    print(f"🎯 Active Model: {current}")
    print()
    
    # Loaded models
    print("📦 Loaded Models:")
    for model in data.get('all_models_loaded', []):
        device_icon = {
            'npu': '⚡',
            'cpu': '💨',
            'gpu': '🔴'
        }.get(model.get('device'), '⚪')
        
        print(f"  {device_icon} {model['model_name']}")
        print(f"     Device: {model['device']} | Recipe: {model['recipe']}")
    
    print()
    
    # Capacity
    max_models = data.get('max_models', {})
    print(f"⚙️  Capacity: {max_models.get('llm', 0)} LLM max")
    
    # Recommendations
    loaded_count = len(data.get('all_models_loaded', []))
    max_llm = max_models.get('llm', 3)
    
    if loaded_count >= max_llm:
        print("\n⚠️  Warning: Maximum models loaded!")
        print("   Consider unloading unused models.")
    
    print()
    print("💡 Quick Commands:")
    print("   lemonade load <model>    - Load a model")
    print("   lemonade unload <model>  - Unload a model")
    print("   lemonade optimize         - Auto-optimize")

def main():
    data = get_status()
    format_status(data)

if __name__ == "__main__":
    main()
