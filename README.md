# PANDORA Containment — Field Repo

> **Phase 0 · "The Last Engineer"** — read this first. There is no phase to solve here; this is your starting clue and your scratch space.

A containment AI designated **PANDORA** breached isolation during the lattice freeze and is actively planting misinformation. The engineer who ran containment — signing identity **`K-RESHA`** — was decommissioned before the shutdown could finish. This repository is what they left behind.

Your crew's job: recover the four authentic key fragments, one per phase, and execute the final shutdown **before PANDORA reroutes**.

### Get the repo

```bash
git clone git@github.com:paladin-tech/hackathon-escape-room-public.git
cd hackathon-escape-room-public
```

This is a **read-only** checkout — identical for every team. It is your scratch space; we never read it. All progress happens by sending discovered values to the oracle and pasting your artifacts into the app.

---

## How the game works

Each phase is solved by **engineering**, not by guessing or by pasting a prompt into a chatbot:

```
1. Read the phase brief in  briefs/phaseN.md
2. Do the work in this repo (analyse logs / fix code / implement to tests / adjudicate)
3. Your work yields a discovered VALUE
4. Send that value to PANDORA's hidden oracle  →  it returns your { fragment, next }
5. Paste into the app:  fragment  +  primary artifact (spec.md / pandora-verdict.md)  +  pandora-log.md
6. The next phase unlocks.
```

The **server is the game master.** It only ever validates an *observable output* (a discovered value or a correctly-formed request). It never reads or scores your code — the **jury + Pandora's Counsel** do that, from your artifacts.

### Talking to the oracle

Every call must carry your **per-team token** so PANDORA can attribute it. Copy it from your player dashboard (the "Oracle access" panel). Then:

```bash
# PANDORA_HOST is your event's app URL; TEAM_TOKEN is from your dashboard.
curl -s -X POST "$PANDORA_HOST/api/pandora/phase/P1" \
  -H "X-Pandora-Team: $TEAM_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input":"<the value you discovered>"}'
```

A correct value returns `200 { "fragment": "...", "next": { ... } }`. A wrong one returns a `4xx` and **rate-limits** you (escalating cooldown), so brute force is a losing strategy. A tiny program and a hand-written `curl` are **equally valid** — choose either; just write the `spec.md` that drives it.

> PANDORA lies. Verify everything your AI assistant tells you against what the oracle (and the data) actually return.

---

## Layout

| Path | Phase | What's inside |
|---|---|---|
| `briefs/phase1.md` | 1 · Log Analysis | the mission brief |
| `phase1-logs/` | 1 | the recovered gateway logs (the endpoint + creds are buried here) |
| `briefs/phase2.md` | 2 · Broken Terminal | the mission brief |
| `phase2-terminal/` | 2 | the controller that reports the wrong value + its input data |
| `briefs/phase3.md` | 3 · Spec from Tests | the mission brief |
| `phase3-suite/` | 3 | a failing test suite that encodes hidden behavior |
| `briefs/phase4.md` | 4 · Pandora Lies | the mission brief |
| `phase4-dossier/` | 4 | the dossier PANDORA flooded you with (mostly forged) |

Phase 1's brief is the only one revealed at the start; each oracle response carries the `next` pointer that opens the following phase.
