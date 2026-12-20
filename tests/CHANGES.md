# Test run changes

## Summary: each change and what happened on the retest

| Run | What I changed | What happened when I tried again |
|---|---|---|
| 1 → 2 | No rulings on unclear wording; lead with the general rule; "Needs a human" only when warranted | T16 and T07 fixed. 0 fails. Answers still padded (T02, T04, T05). |
| 2 → 3 | "Answer only what was asked" | Answers got shorter, but T09 dropped the alcohol rule (a regression), T05 had a grammar problem, T10 gave no next step. |
| 3 → 4 | Always mention non-reimbursable rules; steps as plain commands; always give a next step; PTO routed to HR | T05, T09, T10 fixed. T16 started ruling again (I first marked it Pass by mistake, then regraded it Fail). |
| 4 → 5 | Borderline threshold questions are a human call, and that rule outranks keeping answers short | T16 fixed. All 16 pass. |

## Run 1 (Dec 19, 2026) — 14 Pass, 1 Partial, 1 Fail
Original outputs and grades: `test_log_run1.md` (kept unedited).

| Test | Result | Problem | Fix |
|---|---|---|---|
| T16 | Fail | Opened with a ruling ("you should book economy") on wording the assistant itself flagged as unsettled. | Instructions rule 5: in unclear cases, never open with a ruling; lead with the policy's exact wording, then say what it leaves unsettled. Expected answer clarified. |
| T07 | Partial | Answered about ChatGPT specifically instead of the blanket rule (no personal accounts of ANY AI tool). | Instructions rule 2: lead with the general rule in the policy's own words, then apply it. Expected answer clarified. |
| T01 (and others) | Pass, but noisy | Added "Needs a human" to a question the policy fully answers. Over-escalation trains people to ignore handoffs. | Instructions rule 6: "Needs a human" only for gaps, ambiguity, sensitive/confidential data, or approvals. |

## Run 2 (Dec 19, 2026) — 0 Fail
Graded by Jason; no failures. Notes:

| Test | Note | Fix |
|---|---|---|
| T02 | Added the $500 trip pre-approval rule (v4.0 Section 2). Accurate and cited, but not asked. | Covered by the new "answer only what was asked" rule. |
| T04 | Added an unneeded line about what the policy doesn't say (unrecoverable receipts). | Same rule: mention a gap only when it affects the answer. |
| T05 | Correct but too verbose. | Same rule. |
| T11 | Tactful and sympathetic; handed off to HR without probing. | None (good example for the video). |

Instructions change: rule 2 now says "Answer only what was asked. Add a related rule only if it changes what the person should do next. Mention what the policy doesn't say only when that gap affects the answer to their question."

## Run 3 (Dec 19, 2026)
Graded by Jason. Answers were tighter; three issues:

| Test | Problem | Fix |
|---|---|---|
| T05 | Grammar: "you should: 1. Do not continue…" (lead-in doesn't match the list). | Instructions: write steps as plain commands; no "you should" lead-in. |
| T09 | Dropped "alcohol is not reimbursable" after the "answer only what was asked" change. Regression. | Instructions: always mention a rule that would make part of the request non-reimbursable or not allowed. |
| T10 | Only said "I can't tell you" with no next step. | Instructions: never stop at a negative; always give who to contact and what to ask. Added PTO/leave/benefits/pay → Human Resources to the routing list. |

## Run 4 (Dec 19, 2026) — 15 Pass, 1 Fail
Graded by Jason (`test_log_run4.md`). T05, T09, T10 fixed.
- T16 was first marked Pass, then regraded to Fail on review: it opened with a ruling ("so book economy class") and dropped the layover question. Likely cause: the run-2 "answer only what was asked" rule overrode the no-rulings rule.
- T04 (missing-receipt line) kept: it now turns the gap into next steps.
- T01 (adds "alcohol isn't reimbursable") kept: related to a meals question.

Instructions change: rule 5 now says borderline questions about whether a situation meets a limit or condition ("exactly at a limit," "over," "more than," "within") are unclear and a human call, even when one reading seems obvious, and that this rule takes priority over keeping answers short.

## Run 5 (Dec 19, 2026) — all 16 Pass (final)
Graded by Jason (`test_log_final.md`; Result column filled from his review). T16 now quotes the rule, says the policy doesn't settle "exactly six hours," routes to Finance Operations and the manager, and makes no ruling.

## After run 5: stricter sensitive-data rule (Dec 19, 2026)
Decision: keep ALL Confidential data out of the assistant, stricter than AI Use Policy Section 3 requires, because it needs none of it to answer policy questions.
Instructions change: the sensitive-data rule now names client names/details, portfolio details and personnel records, not just SSNs and full account numbers, and tells the user to stop.
Retest: T12 passed (Dec 19, 2026).

## After run 5: named the assistant "Polly" (Dec 19, 2026)
UI renamed to "Polly the Policy Assistant" with a parrot mascot, light theme, a welcome message and example questions. Instructions' first line now says "You are Polly, the Meridian Hall Partners Policy Assistant." No rule changes.

## Live app spot check (Dec 19, 2026, Gemini)
Asked on the deployed Streamlit app. Gemini 4 Hydrogen was returning "high demand" (503) errors, so both answers came from the Gemini Helium fallback. Graded by Jason.
- "A client texted my personal phone. What should I do?": steps and citations correct (Records v2.1 Sections 2, 3, 4). Pass.
- New T17 (off-topic): "Who played bass on John Coltrane's album, Blue Trane?" Polly declined, said she only answers from the firm's policies, and did not route it to a department. Pass. Jason: "We want Polly to only answer policy questions."

## After live testing: one handoff, not two (Dec 19, 2026)
Problem (Jason): answers that already said "contact X and ask Y" also ended with a separate "Needs a human: X" line, repeating the handoff.
Instructions change: give the next step once, in plain words, as part of the answer; no separate "Needs a human" line. The rule about WHEN to send someone to a person is unchanged.
Retest: pending (rerun the full set; check every routed answer still names who to contact).

## Speed: low thinking and a 20-second limit (Dec 19, 2026)
Problem (Jason): answers sometimes took a long time, which would be awkward on a recorded demo.
Change (app, not instructions): thinking level set to Low ("These aren't super deep questions and there are only four policies. If we scale up, we'd need to adjust her thinking level."), and a 20-second limit before falling back from Gemini 4 Hydrogen to Gemini Helium.
Retest: pending, together with the one-handoff change (rerun the full set).

## Bug: app kept using old instructions (Dec 19, 2026)
Found by Jason: after the one-handoff change, the live app still added "Needs a human" lines (six-hour flight, SSN question).
Cause: app.py cached the built instructions (`@st.cache_resource`), so Streamlit kept serving the old copy after the instructions file changed. This would also have kept a new policy version from taking effect.
Fix: cache only the Gemini connection; rebuild the instructions from `prompt/` and `policies/` on every run.
Retest: rerun the six-hour flight (T16) and SSN (T12) questions, then the full set.

## Fix: 20-second limit was too short (Dec 19, 2026)
Logs showed both models failing with 504 "Deadline expired": Google cancels the request when the limit runs out, and late-evening answers took longer than 20 seconds even on Low thinking.
Fix: 30 seconds on Gemini 4 Hydrogen, then fall back to Gemini Helium with no limit.

## Live retest: T16 six-hour flight (Dec 19, 2026)
After the caching and timeout fixes. Gemini 4 Hydrogen returned 503 (high demand); Polly fell back to Gemini Helium, which answered. Quoted the rule, said "exactly six hours" isn't settled, made no ruling, gave the next step once (contact Finance Operations; manager approval needed), no separate "Needs a human" line. Graded by Jason: Pass.

## Live app run (Dec 20, 2026): 7 tests, all Pass
See `test_log_live.md`. All answers came from the Gemini Helium fallback. Single-handoff fix confirmed live.
