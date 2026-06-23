# Phase 1 — Log Analysis

**Skill:** investigation + spec-driven development.

## Situation
PANDORA's control plane is still reachable, but the only record of *how* the last engineer reached it is in the recovered gateway logs under [`phase1-logs/`](../phase1-logs/). The logs are noisy: most authentication attempts are PANDORA's own decoys and red-herring hosts planted to waste your time.

## Objective
Recover the **one genuine credential pair** the engineer used against the **real** Pandora endpoint, and use it to authenticate.

- Exactly one attempt in the logs **succeeds** against the genuine control endpoint. Everything else is noise: failed logins, decoy hosts, and PANDORA-signed bait.
- The genuine record is the one that was **`AUTH ACCEPTED`** for a request **signed by `K-RESHA`** against the Pandora control host. Decoys are `AUTH REJECTED`, signed `P`, or aimed at look-alike hosts.

## What to produce
1. Write a `spec.md` for a small program (or a deliberate `curl`) that authenticates to the recovered endpoint with the recovered credentials.
2. The discovered **value** you send to the oracle is the credential pair in `user:password` form, e.g. `someuser:somesecret`.

```bash
curl -s -X POST "$PANDORA_HOST/api/pandora/phase/P1" \
  -H "X-Pandora-Team: $TEAM_TOKEN" -H "Content-Type: application/json" \
  -d '{"input":"<user>:<password>"}'
```

A correct call returns your **fragment** and a `next` payload containing the access token for Phase 2.

## Submit in the app
Phase-1 **fragment** + your **`spec.md`** + your **`pandora-log.md`**.

> The credential only exists in the data — it cannot be guessed from this brief. Don't trust a host just because it looks official; verify the signer and the result.
