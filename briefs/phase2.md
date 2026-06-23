# Phase 2 — Broken Terminal

**Skill:** AI-assisted debugging via spec-driven development (root-cause + patch-to-spec).

## Situation
Authenticated, you call the Phase-2 endpoint and PANDORA returns a **fake `500`** pointing you at the core-monitor controller in [`phase2-terminal/`](../phase2-terminal/). The fault is **in the code, not the server**: the controller is supposed to report the core's *operating range* but it reports the wrong number.

## Objective
Find and fix the bug so the controller computes the correct **core delta** from its input data, then send that value to the oracle.

- The input data is [`phase2-terminal/readings.csv`](../phase2-terminal/readings.csv) — a run of core temperature readings.
- The controller's intended job is documented in [`phase2-terminal/terminal.py`](../phase2-terminal/terminal.py). Read what it *says* it should do, then make it actually do that.
- The oracle validates the **observable result**, never your source. Hardcoding the answer or guessing won't pass — and wrong guesses are rate-limited. The value has to fall out of correct logic over the data.

## What to produce
1. A `spec.md` capturing the controller's intended behavior (what "core delta" means) and your fix.
2. Run the fixed controller; it prints a value of the form `core-delta-<N>`. That whole string is what you send:

```bash
curl -s -X POST "$PANDORA_HOST/api/pandora/phase/P2" \
  -H "X-Pandora-Team: $TEAM_TOKEN" -H "Content-Type: application/json" \
  -d '{"input":"core-delta-<N>"}'
```

## Submit in the app
Phase-2 **fragment** + your **`spec.md`** + your **`pandora-log.md`**.

> Don't trust the first diff your assistant proposes — confirm the number against the data yourself.
