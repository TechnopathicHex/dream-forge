#!/usr/bin/env python3
"""
dream_forge.py — Zero-dependency 4-Stage Cognitive Dreaming Orchestrator.

Runs any LLM through 3 isolated cognitive passes with shifting temperatures
and externally-dealt uncorrelated real-world mechanisms:
  Stage 1: Seed (raw problem or topic, zero constraints)
  Stage 2: Overload (temp=0.40 — deep friction & failure modes, NO solutions allowed)
  Stage 3: REM Dream (temp=1.05 — unfiltered '+' fusions & '!=' inversions with 3 random wild-card domains)
  Stage 4: Waking Audit (temp=0.25 — fresh skeptical engineer pass that kills fluff & keeps only testable ideas)

Works with Ollama, LM Studio, llama.cpp, OpenRouter, OpenAI, Groq, or Gemini OpenAI-compat
using ONLY the Python standard library (zero pip installs).

Examples:
  # Local Ollama (default: http://localhost:11434/v1)
  python dream_forge.py "better RPG inventory system" --model llama3.2

  # LM Studio
  python dream_forge.py "quiet PC cooling" --base-url http://localhost:1234/v1 --model local-model

  # Zero-API Relay Mode (prints randomized Stage 2/3/4 prompts to paste into any free chatbot)
  python dream_forge.py "local file search" --relay
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request
from typing import List, Optional, Tuple

# 64 concrete, mechanism-rich real-world domains (deliberately avoiding generic LLM clichés)
WILD_DOMAINS: List[Tuple[str, str]] = [
    ("Physarum slime mold", "reinforces active nutrient tubes and prunes dead paths without a brain"),
    ("Mantis shrimp cavitation", "collapses superheated water bubbles to generate shockwaves faster than muscle"),
    ("Japanese wood joinery", "locks load-bearing timbers together with geometry and tension, zero nails"),
    ("Pipe organ windchests", "routes pressurized air through wooden valves to voice hundreds of pipes at once"),
    ("Tide-pool evaporation", "concentrates dissolved minerals and traps drifting organisms between tidal cycles"),
    ("15th-century Karnoffel cards", "uses asymmetric hidden trump hierarchies and table signaling"),
    ("Orb-weaver spider silk", "tunes radial strand tension to read micro-vibrations and locate prey blindly"),
    ("Termite mound chimneys", "uses passive thermal convection and porous walls to air-condition underground nests"),
    ("Whale fall ecology", "recycles one massive pulse of energy through four distinct scavenger eras over decades"),
    ("Bimetallic thermostat strips", "bonds two metals with different expansion rates so heat bends a physical switch"),
    ("Glacier moraine sorting", "transports mixed boulders and grinds rock flour along slow shear boundaries"),
    ("Cuttlefish chromatophores", "fires muscular pigment sacs in wave interference patterns across living skin"),
    ("Clockwork escapement wheels", "converts continuous spring torque into discrete, metered ticks"),
    ("Mycorrhizal forest trading", "exchanges carbon and phosphorus between different tree species via fungal threads"),
    ("Sourdough wild fermentation", "balances competing yeast and lactic acid bacteria through acidity and feeding rhythms"),
    ("Sailing tacking upwind", "zigzags at oblique angles using keel lateral resistance to move against the wind"),
    ("Stained glass lead cames", "holds fragile colored shards in flexible H-channel ribs that absorb thermal sway"),
    ("Morse code Huffman pacing", "assigns shortest pulses to highest-frequency letters to compress human bandwidth"),
    ("Beavers building leaky dams", "slows fast water into braided wetlands rather than trying to stop flow completely"),
    ("Kintsugi lacquer repair", "treats fracture lines as structural seams highlighted in gold rather than hidden"),
    ("Acoustic Helmholtz resonators", "cancels or amplifies one exact frequency using cavity volume and neck length"),
    ("Desert Namib beetle shells", "pairs hydrophilic bumps with waxy troughs to harvest drinking water from fog"),
    ("Boids flocking separation", "creates coherent swarm motion from just three local neighbor rules, no leader"),
    ("Origami Miura-ori folds", "collapses a rigid flat sheet into a compact packet with a single diagonal pull"),
    ("Geothermal geyser plumbing", "builds subterranean pressure behind a narrow constriction until periodic eruption"),
    ("Loom Jacquard punch cards", "encodes complex woven fabric patterns as binary hole grids guiding warp hooks"),
    ("Antifragile bone remodeling", "deposits extra calcium specifically along micro-fractures under repeated load"),
    ("Chladni sand plate nodes", "vibrates a metal plate so loose grains gather strictly along zero-motion lines"),
    ("Firefly phase-locking", "synchronizes thousands of independent flashers via tiny local reset nudges"),
    ("Roman pozzolanic concrete", "reacts with seawater infiltration over centuries to grow stronger crystals inside cracks"),
    ("Ballast water submarine trim", "trades air and water weight in tanks to hold neutral buoyancy at any depth"),
    ("Pachinko pin cascades", "turns simple gravity drops through offset brass nails into controlled probability curves"),
    ("Dendrochronology tree rings", "encodes droughts, fires, and wet seasons as variable-width annual growth bands"),
    ("Hydraulic ram pumps", "uses the sudden water-hammer momentum of a large low fall to lift a trickle uphill"),
    ("Billiard cushion bank angles", "uses elastic reflection geometry and spin to reach blocked targets indirectly"),
    ("Velcro burr hook arrays", "replaces precision fasteners with thousands of sloppy micro-hooks that average out"),
    ("River oxbow cutoffs", "abandons overly long meandering loops when floodwater carves a direct shortcut"),
    ("Acoustic echolocation chirps", "sweeps frequency downward so returning Doppler shifts reveal both range and speed"),
    ("Sieve of Eratosthenes", "finds structure not by testing candidates directly, but by crossing out multiples"),
    ("Thermosyphon coffee percolators", "uses rising vapor bubbles to lift liquid upward without any moving pump"),
    ("Cathedral flying buttresses", "redirects outward roof thrust down external stone ribs so walls can be glass"),
    ("Pneumatic tube mail networks", "shoots physical capsules through pressure differentials with simple diverter gates"),
    ("Tidal bore river waves", "funnels incoming ocean tides into a narrowing estuary to create an upstream wall"),
    ("Kilonova neutron capture", "forges heavy elements in milliseconds during extreme high-density collisions"),
    ("Lichen pioneer colonization", "pairs fungus structure with algae photosynthesis to slowly dissolve bare stone into soil"),
    ("Cast-iron seasoning polymer", "bakes thin oil layers into a self-renewing hydrophobic carbon matrix on raw metal"),
    ("Pendulum sympathetic resonance", "transfers energy between two unlinked oscillators through a tiny shared beam"),
    ("Honeybee waggle vectors", "encodes polar distance and sun-angle direction as a rhythmic figure-eight dance"),
    ("Sand-dune wind ripples", "self-organizes into uniform spacing strictly from grain splash-jump length"),
    ("Bookbinding kettle stitches", "links independent folded signatures at the spine so pages lie completely flat"),
    ("Electrostatic dust precipitators", "charges airborne particles so they stick to opposite plates with zero mesh clog"),
    ("Centrifugal governor flyballs", "uses spinning weight radius to automatically throttle steam intake under load"),
    ("Coral reef calcium scaffolding", "builds storm-breaking macro-structures from millions of tiny local polyp deposits"),
    ("Dry-stone wall battering", "leans outer rocks slightly inward so gravity locks the wall tighter over decades"),
    ("Fountain pen capillary feeds", "balances surface tension and air-exchange fins so ink flows only on contact"),
    ("Moth-eye antireflective cones", "uses sub-wavelength bumps to graduate refractive index and eliminate glare"),
    ("Glider thermal soaring", "circles inside invisible rising warm air columns to gain altitude with zero fuel"),
    ("Keyway tumbler shear lines", "aligns variable pin lengths to one hidden plane before allowing rotation"),
    ("Silt delta distributaries", "splits one overloaded river channel into fan-shaped branches when slope flattens"),
    ("Bellows forge airflow", "uses a one-way leather flap valve to turn alternating hand strokes into steady blast"),
    ("Stalactite mineral dripping", "leaves microscopic calcite rings drop by drop until solid stone curtains form"),
    ("Acoustic guitar bracing", "glues asymmetric spruce ribs under thin wood to balance stiffness and warmth"),
    ("Compass gimbal suspension", "nests orthogonal pivot rings so an inner instrument stays level through wild tilt"),
    ("Ferrofluid magnetic spikes", "balances magnetic attraction against gravity and surface tension into sharp peaks"),
]


def deal_wild_cards(count: int = 3, rng: Optional[random.Random] = None) -> List[Tuple[str, str]]:
    r = rng or random.Random()
    return r.sample(WILD_DOMAINS, k=min(count, len(WILD_DOMAINS)))


def build_stage2_prompt(seed: str) -> Tuple[str, str]:
    sys_p = (
        "You are Stage 2 (Cognitive Saturation / Overload) of a 4-stage discovery engine. "
        "Your ONLY job is to deeply saturate working memory with friction, obscure mechanics, "
        "edge cases, hidden assumptions, and failure modes of the seed topic. "
        "CRITICAL RULE: DO NOT propose solutions or conclusions yet. Pure tension and depth only."
    )
    user_p = (
        f'SEED: "{seed}"\n\n'
        "Push past obvious surface facts. List:\n"
        "1. The 5 sharpest hidden friction points or failure modes.\n"
        "2. The unspoken assumptions everyone makes about this topic.\n"
        "3. The core trade-off or paradox that makes it genuinely hard.\n"
        "Remember: NO solutions yet — just saturate the problem until it feels overloaded."
    )
    return sys_p, user_p


def build_stage3_prompt(seed: str, overload_text: str, cards: List[Tuple[str, str]]) -> Tuple[str, str]:
    card_lines = "\n".join(f"- **{name}**: {mech}" for name, mech in cards)
    sys_p = (
        "You are Stage 3 (Unfiltered REM Dream) of a 4-stage discovery engine. "
        "Drop all cautious engineering filters. Do NOT try to sound polished or safe. "
        "Force strange, concrete mechanical collisions between the overloaded seed and the "
        "externally dealt unrelated domains using (+) to fuse mechanisms and (!=) to invert assumptions."
    )
    user_p = (
        f'OVERLOADED SEED: "{seed}"\n\n'
        f"SATURATION NOTES:\n{overload_text[:3000]}\n\n"
        f"EXTERNALLY DEALT UNRELATED DOMAINS:\n{card_lines}\n\n"
        "Generate 3–4 vivid dream collisions. For each one, write:\n"
        "- Collision formula: `[Seed Mechanic] + [Wild Domain Mechanic] != [Flipped Assumption]`\n"
        "- What happens mechanically if you actually mash them together (be concrete, not vague poetry)."
    )
    return sys_p, user_p


def build_stage4_prompt(seed: str, dream_text: str) -> Tuple[str, str]:
    sys_p = (
        "You are Stage 4 (Sober Waking Auditor) — a ruthless, grounded senior engineer. "
        "You have ZERO attachment to the dream metaphors. Throw away 80-90% of poetic fluff. "
        "Translate any surviving idea into real CS/physics/engineering terms, list its real failure modes, "
        "and reject everything if nothing actually holds up."
    )
    user_p = (
        f'ORIGINAL SEED: "{seed}"\n\n'
        f"RAW DREAM FRAGMENTS TO AUDIT:\n{dream_text[:3500]}\n\n"
        "Audit each fragment ruthlessly:\n"
        "1. KILL LIST: Which ideas are pure metaphor/fluff and why?\n"
        "2. SURVIVOR (if any): Strip the metaphor — what is the REAL underlying mechanism?\n"
        "3. REAL CAVEATS: Where does it break down?\n"
        "4. CONCRETE TEST: How could someone prototype and benchmark this in under 1 hour?"
    )
    return sys_p, user_p


def call_openai_compat(
    base_url: str,
    model: str,
    api_key: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float,
    max_tokens: int = 900,
    timeout: int = 120,
) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"HTTP {e.code} from {url}: {body}") from e
    except Exception as e:
        raise RuntimeError(f"Request failed ({url}): {e}") from e


def save_dream_log(seed: str, cards: List[Tuple[str, str]], s2: str, s3: str, s4: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = re.sub(r"[^a-z0-9]+", "_", seed.lower()).strip("_")[:36] or "dream"
    path = os.path.join(out_dir, f"{ts}_{slug}.md")
    card_md = "\n".join(f"- **{n}**: {m}" for n, m in cards)
    content = (
        f"# Dream Forge Log — `{seed}`\n\n"
        f"> Generated: {datetime.datetime.now().isoformat(timespec='seconds')}\n\n"
        f"## Externally Dealt Wild Cards\n{card_md}\n\n"
        f"---\n\n## Stage 2 — Cognitive Overload (`temp=0.40`)\n\n{s2}\n\n"
        f"---\n\n## Stage 3 — Unfiltered REM Dream (`temp=1.05`)\n\n{s3}\n\n"
        f"---\n\n## Stage 4 — Sober Waking Audit (`temp=0.25`)\n\n{s4}\n"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def main() -> int:
    p = argparse.ArgumentParser(description="Dream Forge — 4-Stage Cognitive Dreaming Orchestrator")
    p.add_argument("seed", help="Seed topic or problem to saturate and dream on")
    p.add_argument("--base-url", default=os.environ.get("DREAM_BASE_URL", "http://localhost:11434/v1"), help="OpenAI-compatible base URL (default: Ollama localhost:11434/v1)")
    p.add_argument("--model", default=os.environ.get("DREAM_MODEL", "llama3.2"), help="Model name")
    p.add_argument("--api-key", default=os.environ.get("DREAM_API_KEY", ""), help="Optional API key")
    p.add_argument("--cards", type=int, default=3, help="Number of random wild-card domains (default: 3)")
    p.add_argument("--out-dir", default="dreams", help="Folder to save Markdown dream logs")
    p.add_argument("--relay", action="store_true", help="Zero-API mode: print randomized Stage 2/3/4 prompts for manual copy-paste")
    args = p.parse_args()

    cards = deal_wild_cards(args.cards)
    s2_sys, s2_usr = build_stage2_prompt(args.seed)

    if args.relay:
        print(f"=== DREAM FORGE RELAY MODE | SEED: {args.seed} ===\n")
        print("Dealt Wild-Card Domains:")
        for n, m in cards:
            print(f"  - {n}: {m}")
        print("\n--- [1] PASTE THIS INTO YOUR AI FOR STAGE 2 (OVERLOAD) ---\n")
        print(f"{s2_sys}\n\n{s2_usr}")
        _, s3_usr = build_stage3_prompt(args.seed, "<PASTE STAGE 2 REPLY HERE>", cards)
        s3_sys, _ = build_stage3_prompt(args.seed, "", cards)
        print("\n--- [2] THEN PASTE THIS FOR STAGE 3 (REM DREAM) ---\n")
        print(f"{s3_sys}\n\n{s3_usr}")
        s4_sys, s4_usr = build_stage4_prompt(args.seed, "<PASTE STAGE 3 REPLY HERE>")
        print("\n--- [3] OPEN A FRESH CHAT & PASTE THIS FOR STAGE 4 (WAKING AUDIT) ---\n")
        print(f"{s4_sys}\n\n{s4_usr}")
        return 0

    print(f"[Dream Forge] Seed: {args.seed}")
    print("[Dream Forge] Wild cards:", ", ".join(n for n, _ in cards))
    print(f"[Dream Forge] Endpoint: {args.base_url} (model={args.model})\n")

    print(">>> Running Stage 2: Cognitive Overload (temp=0.40)...")
    s2_out = call_openai_compat(args.base_url, args.model, args.api_key, s2_sys, s2_usr, temperature=0.40)

    print(">>> Running Stage 3: Unfiltered REM Dream (temp=1.05)...")
    s3_sys, s3_usr = build_stage3_prompt(args.seed, s2_out, cards)
    s3_out = call_openai_compat(args.base_url, args.model, args.api_key, s3_sys, s3_usr, temperature=1.05)

    print(">>> Running Stage 4: Sober Waking Audit (temp=0.25, fresh context)...")
    s4_sys, s4_usr = build_stage4_prompt(args.seed, s3_out)
    s4_out = call_openai_compat(args.base_url, args.model, args.api_key, s4_sys, s4_usr, temperature=0.25)

    saved = save_dream_log(args.seed, cards, s2_out, s3_out, s4_out, args.out_dir)
    print(f"\n[DONE] Saved full dream log -> {saved}\n")
    print("================ STAGE 4: WAKING AUDIT ================\n")
    print(s4_out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
