# Pilot dashboard outline

A one-page weekly report for a 4–6 week pilot with one team. It answers the three questions from README section 4: Is Polly correct? Is she taking load off Operations? Do people keep using her?

**Audience:** Operations (Polly's owner) and the policy owners (Finance Operations, Compliance, Technology Services).
**Cadence:** weekly, plus a final pilot summary.
**Prerequisite:** production Polly must log each question, answer, rating and handoff, with SSNs and account numbers redacted (README section 3). The prototype doesn't store these yet.

## The weekly report

| Section | Metric | How it's measured | Source |
|---|---|---|---|
| **Usage** | Questions asked | Count of questions this week | Conversation log |
| | People using Polly | Unique users this week | Conversation log |
| | Still using her | Users from week 1 who asked again this week | Conversation log |
| **Time saved** | Questions Polly fully answered | Answers with no handoff to a person | Conversation log |
| | Load on Operations | Routine policy questions Operations received this week, compared with the pre-launch baseline | Operations' inbox/ticket count |
| | Estimated hours saved | Fully answered questions × minutes Operations spends per routine question (an estimate, agreed with Operations before launch) | Calculated |
| **Answer quality** | Accuracy | Share of reviewed answers that pass the four review checks | Weekly review sample |
| | Thumbs-up rate | Thumbs up ÷ all ratings | Ratings |
| | Handoff rate | Answers that sent someone to a person ÷ all answers | Conversation log |
| | Missed handoffs | Reviewed answers that should have gone to a person and didn't | Weekly review sample |
| **Policy gaps** | Top routed topics | The 5 topics most often sent to a person | Conversation log |

**The four review checks** (from the pilot review in HANDOFF.md): Does the cited text actually say this? Is anything important left out? Is the citation right? Should it have gone to a person, and did it?

## Sample week (made-up numbers, to show the layout)

> **Week 3 of 6: Finance team pilot**
>
> - **Usage:** 64 questions from 18 people. 12 of week 1's 15 users came back.
> - **Time saved:** Polly fully answered 49 of 64. Routine questions to Operations: 22, down from a baseline of 58. Estimated 8 hours saved (at 10 minutes per question).
> - **Quality:** 19 of 20 sampled answers passed (95%). Thumbs up: 41 of 46 ratings. Handoff rate: 23%. Missed handoffs: 0.
> - **Policy gaps:** international per diem (6), local client dinners (4), legal holds (2).
> - **Actions:** ask Finance to publish international per diem rates; review the one failed answer with the policy owner and add it to the test set.

## Keep-or-stop criteria (agreed before launch)

- Accuracy stays at or near 100% on questions the policies answer, with zero missed handoffs on sensitive or approval questions.
- Routine questions to Operations drop noticeably from the baseline.
- People are still using Polly four or five weeks in.

If accuracy slips or a sensitive question is mishandled, pause the pilot, fix the instructions, rerun the full test set, and restart.
