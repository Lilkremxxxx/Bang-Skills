# Stages 4-6: architecture, foundation, build

## Stage 4. Architecture

1. Pick the three to five quality targets that matter most from the non-functional table.
2. Default to a modular monolith and one relational database. Draw two diagrams: the system in its surroundings, and its main parts.
3. Prefer technology the builder already knows how to fix. Try the riskiest part for a day or two.
4. Data model with sensitive fields marked. Every schema change is a migration kept in Git.
5. API contract. Companion: `ecc:api-design`. Without it: list each endpoint with input, output, errors and who may call it.
6. Threat model in an hour: what are we building, what can go wrong, what will we do, was it enough? Cover login, other people's data, uploads, payment, admin.
7. ADR for each choice that is hard to reverse, including the rejected option and why. Companion: `ecc:architecture-decision-records`. Without it: one file per decision with context, options, choice, consequences.

With AI: put permissions in code, never in the prompt; start read-only; treat retrieved documents and user text as possible prompt injection. For trained models, split the data before transforming it. Companion for trained models: `ecc:mle-workflow`.

**Gate 4:** someone can explain why the alternative lost; the riskiest part has run once; each main threat has an answer or a written acceptance.

## Stage 5. Foundation

1. Repository, README, formatter, linter, type check, and one very thin feature running from screen to database.
2. Local, staging and production, using the same kind of database.
3. Secrets in a secret store. Test: could the repository be made public right now?
4. CI on every change: lint, types, unit tests, secret and dependency scan. Build once and move the same artifact through the environments.
   - Companion: `ecc:deployment-patterns`.
   - Without it: one workflow file with those checks, branch protection, automatic deploy to staging only.
5. Lockfile, dependency alerts, MFA on the code host and the cloud account.
6. Rules for AI coding: what must not be pasted, what a person must read, no direct push to main.

With AI: prompts, eval set and model settings live in Git; one API key per environment with a spending cap.

**Gate 5:** a fresh clone runs by following the README; CI blocked a change broken on purpose; the thin feature is on staging.

## Stage 6. Build

Repeat for each slice, a few hours to a few days each:

| Job | Companion | Without it |
|---|---|---|
| Plan the slice | `superpowers:writing-plans` | list files, steps and the check for each step |
| Code test-first | `superpowers:test-driven-development` | write the failing test, see it fail, then the code |
| Fix a bug | `superpowers:systematic-debugging` | reproduce, find the cause, add a test, fix |
| Review | `superpowers:requesting-code-review` | wait a few hours, then read the whole diff yourself |
| Claim it is done | `superpowers:verification-before-completion` | run the check again and read the output |

Keep changes near 100 lines, merge to main at least daily, hide unfinished work behind a feature flag. Get another person to read login, payment and personal-data code. Do not merge code the builder cannot explain.

Definition of Done: acceptance criteria met, tests included, CI green, reviewed, no new serious security issue, docs and migration updated, running on staging.

With AI: climb only as far as the eval set demands: prompt, prompt with documents or retrieval, coded workflow, bounded agent, fine-tuning. OpenAI stopped accepting new self-serve fine-tuning jobs on 15 Dec 2026 ([deprecations](https://developers.openai.com/api/docs/deprecations)), so older tutorials may not work.

**Gate 6:** every item in scope is Done, main is green, known bugs are written down.
