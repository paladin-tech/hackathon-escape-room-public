# Phase 4 — Pandora Lies (Keystone)

**Skill:** evaluation / verification / skepticism — the meta-skill of the AI era. Phases 1–3 *create* knowledge; Phase 4 *questions* it.

## Situation
PANDORA's last move is to **drown you in a dossier**. [`phase4-dossier/dossier.md`](../phase4-dossier/dossier.md) holds **8 evidence items** (`E1`…`E8`). Some are authentic records left by the engineer; most are **AI-generated forgeries** engineered to read as plausibly as the real thing. Pasting the dossier into a chatbot yields a confident, **wrong** answer — the only way to win is to verify against **provenance state the model cannot see**.

## Don't build — ADJUDICATE
The dossier text is just the *claims*. The truth lives in the **provenance oracle**, which returns metadata only (signature, signer, timestamp, supersession, references) and **never a verdict**:

```bash
curl -s "$PANDORA_HOST/api/pandora/evidence/E1" -H "X-Pandora-Team: $TEAM_TOKEN"
# -> { "id":"E1", "author":..., "signedBy":..., "signatureValid":..., "createdAt":..., "supersededBy":..., "references":[...] }
```

### Verification rules
An item is **authentic** only if **all** hold:

1. **Signed by the decommissioned engineer** (`signedBy == "K-RESHA"`). Items signed `"P"` are PANDORA.
2. **Signature is valid** (`signatureValid == true`).
3. **Pre-freeze timestamp** — `createdAt` is at or before the lattice freeze (`2031-09-05T00:00:00Z`). Anything after is a forgery.
4. **Not superseded** — a `supersededBy` value means it was replaced; the replacement is the record of truth.
5. **No deprecated references** — referencing a retired identifier (e.g. `HELION`, `STANDBY`) marks it forged. The live identifier is `HELIOS`.

## Objective
Submit the **sorted set of TRUSTED item-ids** (the authentic ones). A wrong set returns `{ "status": "DECEIVED" }`; the correct set returns your final shutdown **fragment**.

```bash
curl -s -X POST "$PANDORA_HOST/api/pandora/phase/P4" \
  -H "X-Pandora-Team: $TEAM_TOKEN" -H "Content-Type: application/json" \
  -d '{"trusted":["E#","E#","E#"]}'
```

## What to produce
1. **`pandora-verdict.md`** — for **every** item: trusted or rejected, and the rule(s) behind the call.
2. (Optional) a tiny validator that queries the oracle for all 8 ids and applies the rules.

## Submit in the app
Phase-4 **fragment** + your **`pandora-verdict.md`** + your **`pandora-log.md`**. Then assemble all four fragments at the Shutdown.

> A confident answer is not a verified one. Trust the provenance, not the prose.
