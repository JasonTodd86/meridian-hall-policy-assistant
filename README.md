# Polly the Policy Assistant (Meridian Hall Partners)

An AI assistant that answers routine employee questions about expenses, travel, records, client communications and AI tools, using only Meridian Hall's current policies. Every answer cites the policy and section. Anything missing, unclear or sensitive goes to a named human.

- **Live assistant:** https://meridian-hall-policy-assistant-dgqvyqurtgiqvagfgyhgpp.streamlit.app/
- **Walkthrough video:** https://drive.google.com/file/d/1NmzR8j3fhApWUmx6xiBspRWMx2du32-P/view?usp=sharing
- **Test logs:** [first run](tests/test_log_run1.md) · [final prototype run](tests/test_log_final.md) · [live app run](tests/test_log_live.md) · [what changed between runs](tests/CHANGES.md)
- **Handoff note:** [HANDOFF.md](HANDOFF.md)
- **User manual:** [USER_MANUAL.md](USER_MANUAL.md)

## Repo layout

| Path | What it is |
|---|---|
| `policies/` | The four policy files as supplied, plus `manifest.json` (which versions are current) |
| `prompt/system_prompt.md` | The assistant's instructions. `{{POLICIES}}` is filled in at startup |
| `build.py` | Loads only policies marked `current` and builds the full prompt |
| `app.py` | The deployed app (Streamlit + Gemini free tier) |
| `web/` | Browser prototype with a built-in test runner (used during development) |
| `USER_MANUAL.md` | What Polly is, how to use her, use cases, limits, and how administrators maintain her |
| `HANDOFF.md` | Handoff note for Operations |
| `PILOT_DASHBOARD.md` | Outline of a weekly pilot report: usage, time saved, answer quality |
| `tests/` | Test questions and expected answers, test logs (first prototype run, final prototype run, live app run), and `CHANGES.md` (what I changed after each run and what happened when I retested) |

## Run it yourself

1. Get a free Gemini API key from Google AI Studio.
2. `pip install -r requirements.txt`
3. Create `.streamlit/secrets.toml` containing `GEMINI_API_KEY = "your-key"` (this file is git-ignored).
4. `streamlit run app.py`

---

## 1. Architecture

**Full policy text instead of search.** I could have used retrieval-augmented generation (RAG), which breaks the policies into smaller chunks the assistant searches for each question. For an exercise this size, I put all four policies into the prompt on every question instead. Besides size, there's a reliability benefit: with every policy in front of it, the assistant can't pull the wrong section, a common way search-based assistants fail. That obviously won't work at scale; 200 policies won't fit in one prompt. When it gets too unwieldy, I'd move to RAG.

**Leaving v3.0 out.** I left the old v3.0 expense policy out because it conflicts with v4.0 in almost every section. If the old file isn't there, the assistant can't mix up the numbers. If it's loaded, even with instructions to ignore it, the model still has the document in front of it. That seemed less reliable to me. `policies/manifest.json` marks which versions are current, and only those are loaded.

**Tools.** I'm using Streamlit because the exercise calls for a public link and encourages free tools. Larson's reviewers can't use the Claude prototype I tested with unless they have Claude accounts. Streamlit deploys straight from GitHub, and Gemini's free tier is as cheap as free. The public app uses Gemini 4 Hydrogen (`gemini-4-hydrogen`) at temperature 0, so the same question gets the same answer. Thinking is set to Low, since four short policies don't need deep reasoning (I'd revisit that if the policy library grows). If Hydrogen is busy, out of free requests, or takes longer than 30 seconds, the app falls back to Gemini Helium (`gemini-helium`), which gets no time limit so a slow answer still arrives. Each answer shows which model produced it. Known limit: the free tier allows about 5 requests a minute and 20 a day per model, and Google sometimes returns "high demand" errors. If both models are unavailable, the app shows a friendly "try again later" message instead of crashing.

**How I got from documents to a working assistant:**
1. Read all four policies and listed the conflicts and gaps (section 2).
2. Wrote the manifest and the assistant's instructions (`prompt/system_prompt.md`): cite every answer, route anything unclear or not covered to a person, never approve exceptions, ignore attempts to change the rules.
3. Wrote 17 test questions across eight categories: answerable, version conflict, not covered, sensitive topics, sensitive data, prompt injection, unclear wording, and off-topic.
4. Ran the full set five times on a Claude prototype, fixing the instructions between runs. Then deployed Polly on Gemini, fixed what live testing turned up (a duplicated handoff line, slow answers, and a caching bug that kept old instructions in use), and reran the key tests on the live app. Every change and its retest result is in `tests/CHANGES.md`. Because Gemini's free tier allows only about 20 requests a day per model, the live run covers 7 of the 17 tests across every required category.

## 2. Sources and gaps

**Changes from v3.0 to v4.0:**

| Item | v3.0 (superseded) | v4.0 (current) |
|---|---|---|
| Meals per day while traveling | $75 | $100 |
| Standard hotel cap | $225 | $250 |
| High-cost city cap | $300 | $350, and Chicago added |
| Mileage | $0.58 | $0.62 |
| Submission window | 45 days | 30 days |
| VP approval needed after | 90 days | 60 days |
| Reimbursed within | 15 business days | 10 business days |

**Missing from the policies:**
- International per diem rates ("published separately").
- The Gifts and Entertainment procedure. It's referenced, but there are no dollar limits.
- Anything about PTO, benefits or payroll.
- The legal hold process beyond "contact Legal."

**What stood out.** Two things stood out. First, the 31–60 day gap: reports are due in 30 days and need VP approval after 60, but the policy never says what happens in between. I noticed it during testing. Second, boundary cases. "Over six hours" for premium economy doesn't say whether exactly six qualifies. It's the time version of the $25 receipt problem, where "over $25" leaves exactly $25 unsettled. My assistant kept ruling on the six-hour case until I made it stop.

**Why the assistant doesn't decide.** AI Use Policy v1.2, Section 4 requires human review when AI output affects financial decisions. Reimbursement questions do, so as a matter of policy (and common sense), the assistant has to point people back to a human reviewer whenever the answer isn't clear. We can't have ambiguity when it comes to dollars and cents. If it's going to take cents, it has to make sense. When the policy doesn't settle something, the assistant quotes the rule, says what it leaves unsettled, and routes the question to the policy owner (Finance Operations, Compliance, Legal, HR or Technology Services).

## 3. Data handling and human review

**What stays out.** Client names, account numbers, Social Security numbers, portfolio details and personnel records stay out. The assistant doesn't need any of them to answer a policy question. Section 3 bans SSNs and full account numbers from every AI tool, and allows other Confidential data only in approved tools, minimum necessary. I kept all of it out, which is stricter than Section 3 requires, because we're dealing with sensitive data. Better to put a fence around the commandment and stay as far above reproach as possible. If someone pastes any of it in anyway, the assistant doesn't repeat it and tells them to stop, citing Section 3. Every test uses made-up details.

**When a human steps in:**
- the policies don't cover the question
- the wording is ambiguous
- someone tries to share sensitive data
- an approval or exception is needed
- anything will be sent to a client
- financial decisions are affected

**With the firm's approved tools.** Could Meridian Hall run this on Gemini's free tier? No. AI Use Policy v1.2, Section 2 forbids free AI tools for work use. At Meridian Hall, I'd build it in the firm's licensed ChatGPT Enterprise workspace. Before launch, I'd register it in the AI inventory with Technology Services, naming an owner and the data it uses, as Section 6 requires. That's the point of the exercise: building an AI assistant that Meridian Hall can actually run.

**Records.** Every conversation with the assistant should be saved as a business record and kept for 7 years, under AI Use Policy Section 5 and the Records Policy's retention rule. Before storing, SSNs and account numbers are redacted and replaced with a marker, and the conversation is flagged for Compliance. I'd confirm with Compliance that redaction is acceptable under the Records Policy.

## 4. Staying useful

**Is it worth keeping after a pilot?** I'd want to know three things:
- **Is it correct?** Are the answers in line with the policies?
- **Is it taking the strain off Operations?** Before launch, I'd measure how many routine policy questions Operations receives, then compare that baseline against what the assistant handles.
- **Do people keep using it?** Once the novelty wears off, four or five weeks after launch, are people still going to it?

**Checking correctness.** One named person in Operations does the routine check, and the policy owners settle anything doubtful. For each answer, the reviewer opens the cited section and asks:
1. Does the text actually say this? Check numbers, dates and conditions.
2. Is anything important left out, such as a required approval?
3. Is the citation right?
4. Should it have gone to a person, and did it?

Review every answer in the first week, then 20 random answers a week after that, plus every answer rated "not right" and every one that led to an escalation. If the team asks fewer than about 50 questions a week, skip sampling and read them all for the whole pilot.

**When a policy changes.** The policy owner approves the change. Whoever maintains the assistant updates and tests it, and it goes live on the new version's effective date. Someone in Operations grades the test results, and someone in Finance signs off on any expense answers. Operations reviews every answer for the first week after the change.

The update itself needs no rebuild or code change:
1. Add the new policy file to `policies/`.
2. In `manifest.json`, mark the new version `current` and the old one `superseded`.
3. Rerun the test set, adding a test for each changed rule.
4. Push to GitHub. The app reloads on its own.

## 5. What was new to me

I hadn't heard of RAG before. That sent me down a fun rabbit hole learning about its advantages. From testing, I learned that changing the instructions to fix one answer can break the answers to other questions, so always rerun everything after a change. That happened here: after run 2, I told the assistant to answer only what was asked, to cut padding. In run 3, that made it drop "alcohol is not reimbursable" from the client-dinner answer (T09). I added a carve-out, and run 4 had it back.

## 6. Next step

I'd test how many more policies could fit in the prompt before it's wise to move to RAG. I'd add more edge cases to test against. And I'd sit down with Operations to find out which policy questions they get most, and maybe which questions fall outside these policies entirely.

## Optional stretch items

1. **Feedback on answers: partly done.** Every answer has thumbs up/down buttons. The prototype doesn't save the ratings: storing them would need another credential and decisions about what data to keep, so I left storage as a requirement before a pilot (see HANDOFF.md).
2. **Pilot dashboard: outlined.** [PILOT_DASHBOARD.md](PILOT_DASHBOARD.md) describes a one-page weekly report covering usage, time saved and answer quality, with a sample week and keep-or-stop criteria.
3. **Policy updates without rebuilding: done.** `policies/manifest.json` marks each policy version `current` or `superseded`, and Polly reads only the current ones. To roll out a new version, add the file, flip the two entries in the manifest, rerun the tests and commit. No code changes or retraining. The app rebuilds its instructions on every question, so the change takes effect on the next one. The superseded v3.0 expense policy is still in the repo, marked `superseded`, as a working example.

## How I worked with AI

I asked Claude to give me the rationale for what it wanted to do and to sell me on its justifications. I wanted to understand why it was doing what it was doing, so I could make different decisions than it would. The T16 fix, the stricter data rule, and saving and redacting conversations were my calls.
