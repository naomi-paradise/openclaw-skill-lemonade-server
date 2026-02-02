#!/usr/bin/env python3
"""
Optimize Lemonade Server for current workload
Automatically load fast models and unload heavy ones
"""

import requests
import sys

EMPEROR_URL = "http://192.168.1.33:8000"

# Fast NPU models for general use
FAST_NPU_MODELS = [
    "Gemma3-4b-it-FLM",
    "Qwen3-4B-VL-FLM",
    "Qwen-2.5-7B-Instruct-NPU"
]

# Heavy GPU models to unload (wait for RTX 5080)
HEAVY_GPU_MODELS = [
    "Qwen2.5-Coder-32B-Instruct-GGUF",
    "Qwen3-Coder-30B-A3B-Instruct-GGUF",
    "Qwen3-30B-A3B-Instruct-2507-GGUF",
    "Cogito-v2-llama-109B-MoE-GGUF",
    "gpt-oss-120b-mxfp-GGUF",
    "Qwen3-Next-80B-A3B-Instruct-GGUF",
    "Nemotron-3-Nano-30B-A3B-GGUF"
]

def get_loaded_models():
    """Get list of currently loaded models"""
    try:
        resp = requests.get(f"{EMPEROR_URL}/api/v1/health", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            return [m['model_name'] for m in data.get('all_models_loaded', [])]
    except:
        pass
    return []

def unload_heavy_models():
    """Unload heavy GPU models"""
    print("🗑️  Unloading heavy GPU models...")
    loaded = get_loaded_models()
    
    unloaded = 0
    for model in HEAVY_GPU_MODELS:
        if model in loaded:
            try:
                resp = requests.post(
                    f"{EMPEROR_URL}/api/v1/unload",
                    json={"model_name": model},
                    timeout=10
                )
                if resp.status_code == 200:
                    print(f"   ✓ Unloaded: {model}")
                    unloaded += 1
            except:
                pass
    
    return unloaded

def load_fast_models():
    """Load fast NPU models"""
    print("⚡ Loading fast NPU models...")
    loaded = get_loaded_models()
    
    loaded_count = 0
    for model in FAST_NPU_MODELS:
        if model not in loaded:
            try:
                resp = requests.post(
                    f"{EMPEROR_URL}/api/v1/load",
                    json={"model_name": model, "ctx_size": 8192},
                    timeout=60
                )
                if resp.status_code == 200:
                    print(f"   ✓ Loaded: {model}")
                    loaded_count += 1
            except:
                pass
    
    return loaded_count

def optimize():
    """Run full optimization"""
    print("🍋 OPTIMIZING LEMONADE SERVER")
    print("=" * 60)
    print()
    print("Strategy: Fast NPU/CPU only (RTX 5080 coming soon)")
    print()
    
    # Step 1: Unload heavy
    unloaded = unload_heavy_models()
    print(f"   Unloaded {unloaded} heavy models")
    print()
    
    # Step 2: Load fast
    loaded = load_fast_models()
    print(f"   Loaded {loaded} fast models")
    print()
    
    # Summary
    print("=" * 60)
    print("✅ OPTIMIZATION COMPLETE!")
    print()
    print("Active Models:")
    models = get_loaded_models()
    for m in models:
        print(f"   • {m}")
    print()
    print("Server is now optimized for speed!")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--npu-only":
        optimize()
    else:
        print("Usage: python3 optimize.py --npu-only")
        print()
        print("This will:")
        print("  1. Unload heavy GPU models")
        print("  2. Load fast NPU models")
        print("  3. Optimize for current hardware")

if __name__ == "__main__":
    main()
