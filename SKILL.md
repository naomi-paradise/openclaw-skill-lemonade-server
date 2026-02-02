---
name: lemonade-server
description: Control Lemonade Server local LLM. Load unload models check status health. Use for managing local LLM models checking server status loading models monitoring performance.
---

# Lemonade Server Control

Manage your local LLM server (Emperor) with ease.

## Quick Start

```bash
# Check server status
@Naomi lemonade status

# Load a model
@Naomi lemonade load Gemma3-4b-it-FLM

# Unload a model
@Naomi lemonade unload Qwen2.5-Coder-32B-Instruct-GGUF

# List all models
@Naomi lemonade list

# Check health
@Naomi emperor health
```

## Commands

### Status & Monitoring
- `lemonade status` - Server status and loaded models
- `lemonade health` - Health check with recommendations
- `lemonade list` - List all available models

### Model Management
- `lemonade load <model>` - Load a model onto NPU/GPU/CPU
- `lemonade unload <model>` - Unload a model to free memory
- `lemonade reload <model>` - Reload a model (fresh instance)

### Optimization
- `lemonade optimize` - Optimize for current workload
- `lemonade clean` - Unload unused heavy models
- `lemonade quick` - Load fast NPU models only

## Scripts

- `scripts/status.py` - Get server status
- `scripts/load_model.py` - Load specific models
- `scripts/unload_model.py` - Unload models
- `scripts/optimize.py` - Auto-optimize for workload

## Examples

```
User: "Load the new Gemma model"
→ python3 scripts/load_model.py Gemma3-4b-it-FLM

User: "Check Emperor status"
→ python3 scripts/status.py

User: "Unload heavy GPU models"
→ python3 scripts/optimize.py --mode=npu-only
```

## Model Recommendations

**Fast (NPU):**
- `Gemma3-4b-it-FLM` - Ultra-fast, vision capable
- `Qwen3-4B-VL-FLM` - Vision-language
- `Qwen-2.5-7B-Instruct-NPU` - Good balance

**Ultra-fast (CPU):**
- `Qwen2.5-0.5B-Instruct-CPU` - Instant response

**Heavy (GPU - needs RTX 5080):**
- `Qwen2.5-Coder-32B-Instruct-GGUF` - Complex coding
- `Cogito-v2-llama-109B-MoE-GGUF` - Advanced reasoning

## Grütze! 🇨🇭

*Ein herzliches Grüezi an den OpenClaw Creator - möge dein Lemonade immer kühl und erfrischend sein!*

Created with ❤️ by Naomi for the OpenClaw Community
