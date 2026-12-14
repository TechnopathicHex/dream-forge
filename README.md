# Dream Forge (`dream-forge`)

A zero-dependency **4-Stage Cognitive Dreaming Orchestrator** (Python CLI + standalone single-file HTML app) that steers any LLM through isolated brain states with shifting temperatures and externally dealt unrelated real-world mechanisms.

## Why Separate Passes Beat One Chat Prompt

1. **Isolated brain states:** Asking an AI to "be wild then critique itself" in a single reply makes the dream cautious and generic. Dream Forge runs three separate passes:
   - **Stage 2 — Cognitive Overload (`temp=0.40`)**: Saturates working memory with edge cases, failure modes, and hidden assumptions — *forbidden from proposing solutions yet*.
   - **Stage 3 — Unfiltered REM Dream (`temp=1.05`)**: Forces concrete mechanical collisions (`+` fuse, `!=` invert) with **3 externally dealt random real-world mechanisms** from a 64-card deck.
   - **Stage 4 — Sober Waking Audit (`temp=0.25`, fresh context)**: A ruthless senior-engineer pass with zero attachment to the dream metaphors — kills 80–90% of fluff and keeps only testable ideas.
2. **Real external randomness:** LLMs default to the same 5 clichés (*beehives, ant colonies, ecosystems*) when asked for random analogies. Dream Forge deals genuinely random mechanisms (*mantis shrimp cavitation, Japanese wood joinery, pipe organ windchests, Helmholtz resonators, Roman pozzolanic concrete*) from an external deck.

---

## Quick Start

### Option A: Browser App (Zero Installs)
Double-click **`dream_forge.html`**:
- **Zero-API Relay Mode**: Works with any free chatbot (ChatGPT, Claude, Gemini) — deals 3 random wild cards and generates 1-click copy prompts for Stages 2 → 3 → 4, with Markdown export.
- **Auto API / Local LLM Mode**: Connect straight to **Ollama**, **LM Studio**, or any OpenAI-compatible API key to run all 4 stages automatically.

### Option B: Python CLI (Stdlib Only, Zero `pip install`)
```bash
# Local Ollama (default http://localhost:11434/v1)
python dream_forge.py "better RPG inventory system" --model llama3.2

# LM Studio
python dream_forge.py "quiet PC cooling" --base-url http://localhost:1234/v1 --model local-model

# OpenRouter / OpenAI / Groq
python dream_forge.py "local file search" --base-url https://openrouter.ai/api/v1 --model google/gemini-2.5-flash --api-key YOUR_KEY

# Zero-API Relay Mode (prints randomized prompts)
python dream_forge.py "local file search" --relay
```

Every automated run saves a clean timestamped Markdown log inside `dreams/`.
