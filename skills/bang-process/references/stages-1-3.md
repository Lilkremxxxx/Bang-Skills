# Stages 1-3: before any application code

## Stage 1. Discovery

Goal: know whose problem it is, whether it is worth solving, and what could kill the idea.

In the first turn, draft items 1, 4 and 6 yourself from what the user already said and mark them "draft, please correct". People correct a draft faster than they fill in a blank. The reply itself states the riskiest assumption, its test and its pass mark, even when they are also in `PROCESS.md`. Ask at most three questions, after the draft.

1. **Problem.** Five to ten lines: who is affected, how, what they do today. No solution in the text.
   - Companion: `ecc:product-lens`. If the idea is still vague, `superpowers:brainstorming` first.
   - Without it: ask the user who had this problem last, what they did, and what it cost them.
2. **Real people.** About five conversations with one user group (starting point). Ask about the last time it happened, not whether they would use an app. Write the questions for the user; they do the talking.
3. **Constraints.** Law, stores, data, money, skills. Open `vietnam-law.md` and `mobile-stores.md` now if they apply, because both can change the schedule.
4. **Riskiest assumption.** List the assumptions, pick the one that kills the product if false, and design the cheapest test. Write the pass mark before running it. Example: "8 of 20 people who see the page leave a phone number".
5. **Success metrics.** Three or four, each with a current value and a target.
6. **Scope.** Must / Should / Could / Won't. Musts take at most 60% of the effort. The "won't do" list is mandatory.

With AI: try the version without AI first, write down what happens when the AI is wrong, and check that the data exists and may be used.

**Gate 1:** problem confirmed by real people; assumption tested against the mark set in advance; affordable for the people and money available. If not: change direction or stop. Stopping here is a good result.

## Stage 2. Requirements

1. One-page PRD: goal, context, assumptions, open questions, what is out.
2. User stories for the first one or two weeks only: "As a ..., I want ..., so that ...".
3. Acceptance criteria per story, including at least one failure case.
   - Companion: `ecc:intent-driven-development`.
   - Without it: write Given / When / Then for one success and one failure per story.
4. Non-functional table with numbers:

| Area | Usable default |
|---|---|
| Web speed | LCP at most 2.5 s, INP at most 200 ms, CLS at most 0.1, at the 75th percentile ([web.dev](https://web.dev/articles/vitals)) |
| Security | OWASP ASVS 5.0.0 level 1 as the floor |
| Accessibility | WCAG 2.2 AA |
| Privacy | purpose, legal basis and retention for every personal field |
| Backup | how much data may be lost (RPO), how fast to be back (RTO) |
| Cost | monthly ceiling |

With AI: "answers well" cannot be tested. Collect 20-50 real cases with expected results (an eval set), and score the simplest approach as a baseline. Companion: `ecc:eval-harness`.

**Gate 2:** every Must can be marked pass or fail by someone else; "fast" and "secure" never stand without a number or a requirement id.

## Stage 3. UX/UI

1. Screens and user flows, including error and empty states.
2. Wireframes on paper, large blocks first.
3. An existing component library; change colour, type and radius only.
   - Companion: `ecc:frontend-design-direction`.
   - Without it: pick one library, one font pair, one accent colour, and reuse them everywhere.
4. Clickable prototype, then a usability test. Give a real task, stay silent, note where people stop. Two rounds of 3-5 people, 20-30 minutes each (starting point). You can write the script and the note sheet. You cannot be the users: a role-played review is a design review and goes in the notes, not in the gate.
5. Accessibility along the way: text contrast 4.5:1, targets at least 24 by 24 CSS px, usable at 320 px width.
   - Companion: `ecc:accessibility`.
   - Without it: go through the main task with the keyboard only, then with a screen reader.

With AI: design the AI notice, the waiting state, the failure state, a "this is wrong" button, and human approval before actions that matter.

**Gate 3:** in the latest round at least 4 of 5 real people finished each main task alone (starting point), and no blocking problem is left.
