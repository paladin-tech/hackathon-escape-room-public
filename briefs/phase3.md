# Phase 3 — Spec from Tests

**Skill:** spec-driven development in reverse — reconstruct a specification from a test suite.

## Situation
The next secret is guarded by a **failing test suite** in [`phase3-suite/`](../phase3-suite/). There is **no prose spec** — the behavior exists only in the assertions. PANDORA may also have planted a misleading legacy case; trust the suite as shipped.

## Objective
Reverse-engineer the behavior the tests imply, implement it in [`phase3-suite/lattice.py`](../phase3-suite/lattice.py), and make the **whole** suite green.

- A partially-green suite emits **nothing**. The fixture-derived secret is only revealed when **every** case passes.
- Run with output shown so you can read the reveal:

```bash
cd phase3-suite && pytest -s
```

When the suite is fully green, the reveal line prints a secret of the form `omega-fixture-<N>`. Send that string to the oracle:

```bash
curl -s -X POST "$PANDORA_HOST/api/pandora/phase/P3" \
  -H "X-Pandora-Team: $TEAM_TOKEN" -H "Content-Type: application/json" \
  -d '{"input":"omega-fixture-<N>"}'
```

## What to produce
1. A reconstructed **`spec.md`** — the specification you inferred from the tests.
2. Your implementation in `lattice.py`.

## Submit in the app
Phase-3 **fragment** + your reconstructed **`spec.md`** + your **`pandora-log.md`**.

> Read all the cases before you code. The rule is small, but the edge cases are where PANDORA hopes you'll guess wrong.
