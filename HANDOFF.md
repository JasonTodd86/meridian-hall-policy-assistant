# Handoff note: Polly the Policy Assistant (for Operations)

**What Polly is:** a chat assistant that answers routine employee questions using the firm's current policies: Expense and Travel v4.0, Records and Communications v2.1, and AI Use v1.2. She cites the policy section she used and, when the policies don't settle a question, tells people who to contact and what to ask.

- Live app: https://meridian-hall-policy-assistant-dgqvyqurtgiqvagfgyhgpp.streamlit.app/
- User manual, test logs and change history: this repo (see README)

**What Polly does not do:**
- approve, deny or promise reimbursement or exceptions
- decide unclear or borderline cases (she quotes the rule and routes the question)
- look up anyone's expense reports, payments or accounts
- give HR, legal, tax or investment advice
- answer anything outside the policy files

**Owner:** not yet named. Operations should name one owner before a pilot starts. That person maintains Polly, runs the tests and reviews answers. Before launch, register Polly in the AI inventory with Technology Services, naming the owner and the data she uses (AI Use Policy, Section 6).

**When a policy changes** (no code changes needed):
1. The policy owner approves the new version.
2. Add the new file to `policies/`.
3. In `policies/manifest.json`, mark the new version `current` and the old one `superseded`.
4. Rerun the tests in `tests/test_cases.json`, adding a test for each changed rule. Operations grades the results; Finance signs off on expense answers.
5. Commit on the new version's effective date. The app picks up the change on the next question.
6. Review every answer for the first week after the change.

**Before a pilot: turn on feedback storage.** In this prototype, the thumbs up/down ratings are shown but not saved. The pilot review below depends on them, so the production version must store each rating with its question and answer.

**Pilot review:**
- First week: read every answer.
- After that, each week: 20 random answers, plus every answer rated thumbs-down and every one that sent someone to a person. If the team asks fewer than about 50 questions a week, read them all.
- For each answer, open the cited section and check: Does the text say this? Is anything important left out, such as an approval? Is the citation right? Should it have gone to a person, and did it?
- Questions that keep getting routed to a person show where a policy has gaps. Send them to the policy owner (Finance Operations, Compliance, Legal, HR or Technology Services).

**Known limits of the prototype:**
- It runs on Google Gemini's free tier: about 5 questions a minute and 20 a day per model. Polly falls back from Gemini 4 Hydrogen to Gemini Helium when the first is busy, but at peak times both can be slow or unavailable.
- She only keeps the last few messages of a conversation.
- The free tier isn't an approved tool under the AI Use Policy. Production must move to the firm's licensed ChatGPT Enterprise workspace (README, section 3), save conversations as business records with SSNs and account numbers redacted, and confirm the redaction approach with Compliance.
