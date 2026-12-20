# Handoff note — Operations

**What it is:** a chat assistant that answers routine policy questions using the four current policies. It cites the section it used and tells people who to contact when the policies don't answer their question.

**What it does not do:**
- approve anything
- look up anyone's expense reports or payments
- give HR, legal or tax advice
- know anything that isn't in the policy files

**Owner:** _TBD: name an owner in Operations_. Before launch, register the assistant in the AI inventory with Technology Services (AI Use Policy §6).

**When a policy changes:**
1. Add the new file to `policies/`.
2. In `manifest.json`, mark the new version `current` and the old one `superseded`.
3. Commit. The app redeploys on its own.
4. Rerun the tests in `tests/test_cases.json` and add a test for each changed rule.
5. Get sign-off from the policy owner before announcing the change.

**Check weekly during the pilot:**
- answers marked "not right"
- a random sample of 20 answers checked against the policy text
- questions that keep getting escalated, since those show where a policy has gaps

Send recurring gaps to the policy owner (Finance Operations, Compliance or Technology Services).

**Known limits:**
- It runs on a free tier, so it may slow down under heavy use.
- Long conversations only carry the last 6 turns.
- The production version must move to the firm's approved tools (Copilot or ChatGPT Enterprise). See README §3.
