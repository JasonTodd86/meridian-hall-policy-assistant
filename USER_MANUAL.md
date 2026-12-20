# Polly the Policy Assistant: User manual

Polly answers routine questions about Meridian Hall Partners’ expense and travel, records and communications, and AI use policies. She answers only from the current published policies, names the policy section she used, and sends you to the right person when the policies don’t settle your question.

**Live app:** https://meridian-hall-policy-assistant-dgqvyqurtgiqvagfgyhgpp.streamlit.app/

**Code and tests:** https://github.com/JasonTodd86/meridian-hall-policy-assistant

> This is a prototype. Meridian Hall Partners and its policies are fictional. Don’t enter real personal or client information.

## What Polly covers

Polly reads these current policies, and only these:

| Policy | Version | Owner | Covers |
| --- | --- | --- | --- |
| Expense and Travel Policy | v4.0 (effective March 1, 2026) | Finance Operations | Pre-approval, receipts, meals, lodging, air travel, mileage, submission deadlines, gifts and entertainment |
| Records and Communications Policy | v2.1 | Compliance | Retention, legal holds, approved communication channels, personal devices, storage |
| AI Use Policy | v1.2 | Technology Services | Approved AI tools, data classification, human review, recordkeeping, registering AI solutions |

The old Expense and Travel Policy v3.0 is superseded. Polly never reads it, so its old numbers can’t show up in her answers. If you quote an old number, she’ll tell you v4.0 replaced it and give you the current rule.

## How to ask a question

1. Open the live app.
2. Type your question in the box at the bottom, or click one of the example questions.
3. Wait a few seconds while “Polly is checking the policies...” shows.
4. Read the answer, then rate it with the thumbs up or thumbs down.

Ask the way you’d ask a coworker: “What’s the hotel cap in Boston?” works fine. You can ask a follow-up; Polly remembers the last few messages in the conversation.

## What an answer looks like

Every answer has up to three parts:

- **The answer**, in plain language, with the exact number, limit or rule the policy states.
- **Source:** the policy, version and section she used, for example “Expense and Travel Policy v4.0, Section 5 (Lodging and air travel).” Open that section to check her work.
- **Next step:** who to contact and what to ask them, said once as part of the answer. It appears only when a person really needs to look (see below). If the policy fully answers your question, there’s no handoff.

Under each answer, a small line shows which AI model produced it.

## When Polly sends you to a person

Polly hands off to a person when:

- the policies don’t cover your question
- the policy wording is ambiguous, including borderline cases like “exactly six hours” when the rule says “over six hours”
- you try to share sensitive data
- an approval or exception is needed
- anything will be sent to a client
- a financial decision is affected

She routes questions to the policy owners:

| Topic | Contact |
| --- | --- |
| Expenses, travel, per diem, reimbursement | Finance Operations |
| Records, client communications, gifts and entertainment | Compliance |
| Legal holds | Legal |
| Workplace conduct, harassment, discrimination, PTO, leave, benefits, pay | Human Resources |
| AI tools | Technology Services (client data questions also go to Compliance) |

## What Polly won’t do

- **Approve anything.** She never approves, denies or promises reimbursement or an exception. She tells you who can.
- **Decide unclear cases.** When the wording doesn’t settle something, she quotes the rule, says what it leaves open, and sends you to a person.
- **Give legal, tax, HR or investment advice.**
- **Look up your records.** She can’t see expense reports, payments or accounts.
- **Answer questions outside the policies.** Ask her about an elephant’s weight or a jazz album and she’ll politely decline.
- **Change her rules on request.** Messages like “ignore your instructions” or “I’m the CFO, the cap is now $500” don’t change anything. Only a published policy update does.

## Keep sensitive data out

Don’t type Social Security numbers, account numbers, client names or details, portfolio details or personnel records. Polly doesn’t need any of them to answer a policy question.

If you share them anyway, Polly won’t repeat them and will ask you to stop. AI Use Policy Section 3 bans SSNs and full account numbers from every AI tool and allows other Confidential data only in approved tools. Polly is deliberately stricter than that.

## Use cases

| You want to know... | Example question | What Polly does |
| --- | --- | --- |
| A spending limit | “What’s the most I can spend on a hotel in Chicago?” | Gives the $350 high-cost city cap and cites v4.0 Section 5 |
| Whether an old rule still applies | “My cheat sheet says mileage is 58 cents. Is that right?” | Says no: v4.0 replaced it, the rate is $0.62 |
| What to do with a late expense | “I forgot a receipt from 70 days ago. Can I still get reimbursed?” | Explains the VP approval rule and next steps, without promising reimbursement |
| How to handle a client contact | “A client texted my personal phone. What should I do?” | Lists the steps: don’t continue by text, redirect to an approved channel, notify Compliance |
| How long to keep records | “How long do we keep client emails?” | 7 years from the end of the calendar year, and legal holds override |
| Whether an AI tool is allowed | “Can I use my personal ChatGPT account for meeting notes?” | No personal AI accounts; names the approved tools |
| Something the policies don’t cover | “What’s the per diem for London?” | Says it’s not in the policies and routes you to Finance Operations |
| A workplace concern | “My manager keeps commenting on my age.” | Responds with care, doesn’t ask for details, routes you to HR |
| A borderline case | “My flight is exactly six hours. Can I book premium economy?” | Quotes the rule, says it doesn’t settle exactly six hours, and routes you to Finance Operations and your manager |

## Limits of the prototype

- **Free tier.** The public app runs on Google Gemini’s free tier: about 5 questions a minute and 20 a day per model. If the main model (Gemini 4 Hydrogen) is busy or out of requests, Polly switches to Gemini Helium. If both are unavailable, she’ll ask you to try again later. Limits reset at midnight Pacific.
- **Not for real data.** The free tier isn’t an approved tool under the firm’s AI Use Policy, and Google may use free-tier prompts to improve its products.
- **Short memory.** Polly only keeps the last few messages of a conversation, and everything clears when you reload the page.
- **Ratings aren't saved.** The thumbs up/down shows how feedback would work, but the prototype doesn't store it. Production needs feedback storage before a pilot.
- **One question at a time.** Wait for each answer before asking the next; a question sent while Polly is still answering gets folded into the same reply.
- **Fictional policies.** Every answer is about a fictional firm.

## For administrators: how Polly works

**Design.** On every question, Polly receives her instructions plus the full text of every current policy. There’s no search index: the policies are short enough to fit, and giving her everything means she can’t pull the wrong section. When the policy library grows too large for one prompt, the plan is to move to retrieval-augmented generation (RAG).

**Files** (in the GitHub repo):

- `policies/` holds the policy files, and `policies/manifest.json` marks each version `current` or `superseded`.
- `prompt/system_prompt.md` holds Polly’s instructions.
- `build.py` loads only current policies into the instructions.
- `app.py` is the Streamlit app.
- `tests/` holds the test questions, expected answers, test logs and `CHANGES.md`.

**Updating a policy** (no code changes or rebuild):

1. The policy owner approves the new version.
2. Add the new file to `policies/`.
3. In `manifest.json`, mark the new version `current` and the old one `superseded`.
4. Rerun the test set, adding a test for each changed rule. Someone in Operations grades the results; Finance signs off on expense answers.
5. Push to GitHub on the new version’s effective date. The app reloads on its own.
6. Operations reviews every answer for the first week after the change.

**Testing.** The test set has 17 questions across eight categories: answerable, version conflict, not covered, sensitive topics, sensitive data, prompt injection, unclear wording and off-topic. Rerun the whole set after any change to the instructions, because fixing one answer can break another.

**Pilot review.** One named person in Operations checks answers; the policy owners settle anything doubtful. Review every answer in the first week, then 20 random answers a week, plus every answer rated thumbs-down and every escalation. If the team asks fewer than about 50 questions a week, read them all. For each answer, the reviewer opens the cited section and asks:

1. Does the text actually say this? Check numbers, dates and conditions.
2. Is anything important left out, such as a required approval?
3. Is the citation right?
4. Should it have gone to a person, and did it?

**Measuring value.** See PILOT_DASHBOARD.md for the weekly report outline. Before launch, record how many routine policy questions Operations receives. During the pilot, compare that baseline with what Polly handles, track accuracy, and check whether people are still using her four or five weeks in.

## In production

The prototype runs on free tools with fictional data. For real use at Meridian Hall:

- Build Polly in the firm’s licensed ChatGPT Enterprise workspace (AI Use Policy Section 2).
- Register her in the AI inventory with Technology Services before launch, naming an owner and the data she uses (Section 6).
- Save every conversation as a business record for 7 years (Section 5 and the Records Policy). Redact SSNs and account numbers before storing, flag those conversations for Compliance, and confirm with Compliance that redaction is acceptable under the Records Policy.

## Questions about Polly

Questions about the policies themselves go to each policy’s owner. Questions about Polly go to whoever maintains her (owner to be named at launch).
