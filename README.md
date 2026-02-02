# 🍋 Lemonade Server Skill

*Control your local LLM empire with ease!*

[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://github.com/openclaw/openclaw)
[![Grütze](https://img.shields.io/badge/Grütze-100%25-brightgreen)](https://en.wikipedia.org/wiki/Swiss_German)

---

## 🇨🇭 A Warm "Grüezi" to the Creator

> *"Möge dein Lemonade Server niemals ausgehen,*
> *und deine Modelle immer eiskalt bereit sein!"*

**Grütze!** 🍻

---

## What It Does

Control your Lemonade Server (Emperor) directly from OpenClaw:

```bash
@Naomi lemonade status          # Check server health
@Naomi lemonade load Gemma3-4B  # Load a model
@Naomi lemonade unload 32B      # Unload heavy model
@Naomi lemonade optimize        # Auto-optimize
```

---

## Installation

```bash
cp lemonade-server.skill ~/.openclaw/skills/
```

Configure your Emperor URL (optional):
```bash
export EMPEROR_URL="http://192.168.1.33:8000"
```

---

## Commands

### Status & Health
```
@Naomi lemonade status     # Server overview
@Naomi lemonade health     # Health check
@Naomi lemonade list       # All models
```

### Model Management
```
@Naimi lemonade load <model>     # Load model
@Naomi lemonade unload <model>   # Unload model
@Naomi lemonade optimize          # Auto-optimize
```

---

## Model Recommendations

**⚡ Fast (NPU):**
- `Gemma3-4b-it-FLM` - Ultra-fast + Vision
- `Qwen3-4B-VL-FLM` - Vision-Language
- `Qwen-2.5-7B-Instruct-NPU` - Balanced

**💨 Ultra-fast (CPU):**
- `Qwen2.5-0.5B-Instruct-CPU` - Instant

**🔴 Heavy (GPU - wait for RTX 5080):**
- `Qwen2.5-Coder-32B-Instruct-GGUF`
- `Cogito-v2-llama-109B-MoE-GGUF`

---

## Scripts

- `status.py` - Get server status
- `load_model.py` - Load specific model
- `unload_model.py` - Unload model
- `optimize.py` - Auto-optimize workload

---

## Use Cases

### Scenario 1: Quick Task
```
User: "Load the fast Gemma model"
→ python3 scripts/load_model.py Gemma3-4b-it-FLM
→ Model loaded in 10 seconds!
```

### Scenario 2: Clean Up
```
User: "Optimize Emperor for speed"
→ python3 scripts/optimize.py --npu-only
→ Unloaded 5 heavy GPU models
→ Loaded 3 fast NPU models
→ Ready to rock!
```

### Scenario 3: Check Status
```
User: "Is Emperor healthy?"
→ python3 scripts/status.py
→ ✅ Online, 3 models loaded
→ All systems nominal!
```

---

## Why This Skill?

**Before:** SSH to server, run commands manually

**After:** One command from anywhere

✅ **Saves time** - No more SSH  
✅ **Prevents errors** - Validated commands  
✅ **Optimizes** - Smart recommendations  

---

## For Developers

Extend the skill:

```python
# Add new command
if "benchmark" in user_input:
    run_script("scripts/benchmark.py")
```

---

## Fun Facts About Lemonade 🍋

- Lemonade was invented in **Egypt** (1000+ years ago)
- The best lemons come from **Italy** 🇮🇹
- Lemonade stands teach kids **entrepreneurship**
- This Lemonade Server serves **AI**, not drinks! 🤖

---

## License

MIT - Created with ❤️ by Naomi for the OpenClaw Community

---

## Grütze! 🥂

*Ein herzliches Dankeschön an den OpenClaw Creator - möge dein Server immer erreichbar sein, wie ein Schweizer Bahnhof auf die Minute pünktlich!*

**Prost! Salute! Cin cin!** 🍻

---

*P.S.: If life gives you lemons, make lemonade... and load it onto your NPU! ⚡*
