---
name: random
description: >-
  Algorithmic Weighted Random Fusion generator: randomly combines studio rooms, body/face modes, gestures, camera moves, JJ shakes, and voice/non-voice audio into fresh conflict-free prompts.
---

# /random — Algorithmic Weighted Fusion Randomizer

When the user invokes `/random` (e.g., `/random 3 variasi baju gamis` or `/random non-suara` or `/random pakai suara`), execute the weighted combination algorithm from `fusion/fusion_engine.py`:

## Algorithm Logic
1. **Combinatorial Space**: Computes from `7 face/body modes × 10 studios × 8 gestures × 8 camera movements × 6 JJ modes × 6 audio modes × 4 lighting styles = 26,880 unique combinations`.
2. **Conflict Guard**:
   - Automatically prevents `/faceless` from pairing with facial expressions (`tersenyum`) by routing to tactile gestures (`pegang_kain`).
   - Respects user constraints (`mode suara` vs `mode non-suara`, `tanpa JJ` vs `pakai JJ`).
3. **Output**: Generates **3 distinct randomized Fusion IDs (`KZN-XXXX`)** with ready-to-copy English prompts + Indonesian audio/editing notes.

