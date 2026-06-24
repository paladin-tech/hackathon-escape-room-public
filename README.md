# PANDORA Containment — Field Repo

> **Phase 0 · "The Last Engineer"** — read this first. There is no phase to solve here; this is your starting clue and your scratch space.

A containment AI designated **PANDORA** breached isolation during the lattice freeze and is actively planting misinformation. The engineer who ran containment — signing identity **`K-RESHA`** — was decommissioned before the shutdown could finish. This repository is what they left behind.

Your crew's job: recover the authentic key fragments PANDORA scattered and execute the final shutdown **before PANDORA reroutes**. How many, in what order, and what each demands of you is revealed **in the app, one phase at a time** — PANDORA never lets you see the whole board.

> This repository is your **scratch space** — identical for every team, and we never read it. All progress happens by sending discovered values to PANDORA's oracle and pasting your artifacts into the app. (Clone instructions are in the app's start screen.)

---

## How the game works

Each phase is solved by **engineering**, not by guessing or by pasting a prompt into a chatbot:

```
1. Read the current phase brief IN THE APP (it unlocks one phase at a time)
2. Do the work the brief describes — using the files here when it points you at them
3. Your work yields a discovered VALUE
4. Send that value to PANDORA's hidden oracle  →  it returns your { fragment, next }
5. Paste into the app:  fragment  +  primary artifact (spec.md / pandora-verdict.md)  +  pandora-log.md
6. The next phase unlocks.
```

> **Briefs and read-only materials live in the app, not here.** Each phase's brief — and any evidence you only need to *read* (logs, dossiers) — appears on its lock page the moment that phase unlocks. This repo holds only the **runnable** files some phases ask you to fix or implement; the brief tells you which, and when.

> **New here? Read [`spec-template.md`](./spec-template.md) first.** Every phase wants a `spec.md` and the jury scores it. The template shows how to write one that captures *your* reasoning instead of outsourcing the puzzle to your AI — the same skeleton works for all four phases.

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

The repo root holds the runnable working files. The names are deliberately plain and carry **no phase numbers** — your in-app brief tells you which file to touch, when, and why. Don't assume a file is in play until the brief points you at it.

```
terminal.py      readings.csv
lattice.py       test_lattice.py
```

Everything else — what each phase is, the order, and any read-only evidence — is revealed in the app as you go; each oracle response carries the `next` pointer that opens the following phase.
