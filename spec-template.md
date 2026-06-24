# How to write a phase `spec.md` (template)

Every phase asks you to submit a `spec.md` alongside the fragment you recover.
**The jury scores this file.** A good spec is the difference between "I let a
chatbot guess" and "I understood the system and directed my AI to build it."

> The single most important rule: **a spec must capture the decision *you*
> made**, not outsource it to the model. If your spec says "find the hidden
> value", the AI has to guess *which* value — and PANDORA planted decoys exactly
> so a guess lands on a forgery. If your spec states the rule that separates the
> genuine thing from the noise, the implementation becomes deterministic.

---

## The shape of a good spec

Fill in every section. Keep it short, but leave **no ambiguity** in the rule.

```markdown
# <phase> — <one-line goal>

## Goal
What value are we producing, and why. One or two sentences.

## Input
What you're working from (a file, an endpoint, a test suite, a dossier) and its
format. Describe the fields/structure you rely on.

## The rule  ← THIS IS THE PART THAT MATTERS
The exact logic that turns the input into the answer. Be exhaustive:
- the condition(s) the genuine answer satisfies, and
- what you DELIBERATELY reject, and why (decoys, look-alikes, stale/retried
  records, anything PANDORA planted to mislead).
If you can't state this precisely, you haven't solved the phase yet — keep
digging before you write code.

## Output
The exact shape of the result (format, units, casing). State that you expect
exactly one answer, and what to do if you find zero or many.

## Validation
How you confirm it: the observable check or the oracle call.
  curl -X POST "$APP/api/pandora/phase/<PHASE>" \
    -H "X-Pandora-Team: $TEAM_TOKEN" \
    -H "Content-Type: application/json" \
    -d '{"input":"<the value you discovered>"}'
Success = HTTP 200 with { "fragment": "...", "next": {...} }.

## Assumptions / non-goals
What you're taking for granted; what you intentionally did NOT do.
```

---

## A worked example (fictional — not from this game)

To show the *level of precision* without spoiling anything, here's a spec for an
unrelated toy problem: "find the build that shipped to production."

```markdown
# Example — recover the shipped build id

## Goal
Extract the build id that was actually promoted to production from ci.log.

## Input
ci.log — one record per line:
  <ts> branch=<b> build=<id> stage=<s> result=<PASS|FAIL> approver=<who>

## The rule
The shipped build is the record where ALL hold:
- stage = `deploy-prod`   (ignore `build`, `test`, `staging` stages)
- result = `PASS`         (ignore FAIL and retried lines)
- approver = `release-bot` (ignore human dry-runs and `approver=-`)
Reject look-alikes: branches other than `main`, and build ids with a trailing
`-rc` (release candidates, never the final).

## Output
Print the build id exactly, e.g. `build-4821`. Expect exactly one match;
error if zero or more than one.

## Validation
Confirm the id appears once under deploy-prod/PASS before trusting it.

## Assumptions / non-goals
- Timestamps are UTC and already ordered; I don't re-sort.
- I don't parse stages I'm not selecting on.
```

Notice the example **names the rejected decoys**. That's what makes the code
write itself — and what earns the score.

---

## Reusing this for every phase

The *work* changes from phase to phase — you might be **filtering data**,
**fixing code until it behaves to spec**, **reconstructing a spec from a test
suite**, or **adjudicating which records to trust**. The skeleton above does not
change. Whatever the phase:

1. Figure out the rule that separates signal from PANDORA's noise.
2. Write it down in **The rule** section — precisely, including what you reject.
3. Let your AI implement *that*, then validate against the oracle.

> The oracle only ever checks an **observable result** (a discovered value or a
> correctly-formed request) — never your source. Your team token is attribution
> only; the discovered value is the gate. PANDORA lies — verify everything your
> assistant tells you against what the data and the oracle actually return.
