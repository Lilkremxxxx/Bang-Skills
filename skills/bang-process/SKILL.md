---
name: bang-process
description: Use when a website, app, AI product or other software is being taken from idea to production, when someone asks what to do next, whether a product is ready to launch, or how to run it after launch, or when the user types /bang-process. Vietnamese triggers include "làm app từ đầu", "xây web từ A đến Z", "quy trình chuẩn", "đã sẵn sàng lên production chưa", "deploy tối nay", "sau khi ra mắt thì làm gì". Not for a single bug fix or a small edit.
---

# Bang-process

Take a product through 11 stages, each closed by a gate. A gate opens on evidence, not on effort or a deadline. The user decides every gate; you gather the evidence and say plainly what is missing.

Reply in the user's language and explain each technical term once. Assume a solo builder unless told otherwise.

**A one-off fix or small edit does not need this skill.** Do the edit and stop here.

## Start

1. **Companions.** Look in your list of available skills for the companions, for example `superpowers:brainstorming` and `ecc:product-lens`. Some tools list them without the prefix (`brainstorming`, `product-lens`); that counts as present. If either group is absent, do this turn's job with the "Without it" steps, then close the reply with the short offer in `references/companions.md`. When the user asks what is installed or missing, or about setup, answer that first, with the install commands from that file.
2. **Tracking file.** Read `PROCESS.md` in the project root. If there is none, create it from `templates/PROCESS.md`. If you cannot write files, show it in the reply.
3. **Find the stage.**
   - The user says which stages are done: take their word, record "stated by user, <date>" as the evidence, and work on the stage they asked for.
   - They do not say: it is the earliest stage whose gate has no evidence.
   - Two moments need the evidence itself: writing application code for an idea nobody has tested (gate 1), and launching to real users (gate 8).
4. **Open only that stage's reference file and do the job the user asked for in this turn.** An empty folder or a missing file does not hold back a plan, a test or a script: state your assumptions in a line and write it.
   - A closed gate limits what gets built or launched. It does not hold back requirements, a plan, a design, a data model or a test: deliver those in full in the same reply, marked as a draft if an earlier gate is open, and put the verdict after them.
5. **Write the gate verdict** once the stage's work is done.

## Stages

| # | Stage | The gate opens when | Read |
|---|---|---|---|
| 1 | Discovery | **Real people showed the problem exists; the riskiest assumption was tested** | `references/stages-1-3.md` |
| 2 | Requirements | Every must-have can be marked pass or fail | same |
| 3 | UX/UI | **Real users finished the main task on a prototype** | same |
| 4 | Architecture | Hard-to-reverse choices and main threats are written down | `references/stages-4-6.md` |
| 5 | Foundation | CI blocks a deliberately broken change; no secrets in Git | same |
| 6 | Build | Every item in scope meets the Definition of Done | same |
| 7 | Testing | **No serious open bug on the exact build to be released** | `references/stage-7.md` |
| 8 | Ready to operate | **A backup was restored, a rollback was tried, an alert arrived** | `references/stages-8-9.md` |
| 9 | Release | All users are on it and signals are normal | same |
| 10 | Monitoring, incidents | Each incident left a fix in the backlog | `references/stages-10-11.md` |
| 11 | Maintenance, retirement | Next work has evidence, or the service is closed cleanly | same |

Gates in bold are full stops: end your turn and wait for the user's decision. For the others, self-check, record the result and go on.

Also read, whenever they apply and whatever the stage:
- `references/vietnam-law.md`: users in Vietnam, or a builder in Vietnam, and the product handles personal data or uses AI.
- `references/mobile-stores.md`: anything that ships through Google Play or the App Store.

## Order

Stages 1 to 3 finish before application code starts. Validation that runs "in parallel with the MVP" arrives after the money is spent, so offer something smaller to test instead: an interview script, a landing page, a hand-run service, a clickable prototype. Stages 6 and 7 repeat per feature; 9 to 11 repeat per release.

For a school exercise, or a tool only the user will use, the demand test in stage 1 is WAIVED without asking. Note it in one line and go on to the work, code included.

## Gate verdict

Write it in the reply and in `PROCESS.md`, in this shape:

```
Gate 8 (ready to operate): NO-GO
| Condition | Evidence | State |
| Backup restored once | none given | MISSING |
| Tenant A cannot read tenant B | test/access.spec.ts, 14 passed | OK |
Blockers: restore drill (about 30 min), alert test (10 min)
Next action for you: ...
```

- **GO** needs evidence for every condition: a file, a command's output, or something the user says they saw. "Tests are green" is evidence for tests only.
- **WAIVED** is the user's to give. Record who accepted the risk and what the risk is.
- When the user wants to launch now, put the verdict and blockers first, then any commands, marked as valid only once the blockers are closed. Give the time each blocker needs and the smallest safe release that could still happen today.

## Companion skills

The stage files name one companion skill per job. When it is in your list of available skills, load it **before** you start that job, with the Skill tool in Claude Code or the way your tool loads skills; naming it in the reply is not using it. Invoke that one only. Both plugins have their own plan, test-first and review flow, and running both doubles the work: Superpowers owns the coding loop, ECC is called for single jobs. If a named skill is missing, use the "Without it" steps beside it.

## Before you finish a turn

- `PROCESS.md` shows the current stage, the verdict and the next action.
- Every number or rule marked "starting point" is presented as one, not as a standard.
- Legal and store rules carry their check date and a reminder to verify them.
