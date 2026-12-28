# Companion plugins: check, offer, fall back

Bang-process calls single skills from two plugins. It works without them, with less detail.

| Plugin | Used for | Stages |
|---|---|---|
| Superpowers | brainstorming, planning, test-first coding, debugging, review | 1, 6 |
| ECC | product check, acceptance criteria, ADR, API, deployment, E2E, security, launch audit | 1-5, 7-9 |

## 1. Find out what is there

If `PROCESS.md` already records a decision about companions, respect it and skip this file.

Otherwise go by your list of available skills, then confirm with `claude plugin list --json` if you can run commands:

| What you see | Meaning | Do |
|---|---|---|
| Skill names present | Ready | Continue |
| Plugin listed, `"enabled": true`, skills not in your list | Installed after this session started | Ask for a new session. Until then read `<installPath>/skills/<skill>/SKILL.md` directly |
| Plugin listed, `"enabled": false` | Switched off | Ask, then `claude plugin enable <id>` |
| Plugin not listed | Not installed | Step 2 |
| Command fails or is not allowed | Cannot confirm | Say so, treat the plugin as missing, step 2 |

The id may end in a different marketplace name (`superpowers@claude-plugins-official`, `superpowers@superpowers-dev`). Match on the part before `@`. One plugin can be missing while the other is present; report each one.

## 2. Offer once, after the work

Unless the user asked about plugins or setup, the offer is the last thing in the reply, at most three lines, after the job is done with the fallback steps: which plugin is missing, what it would add, and "say yes and I will give you the install steps". The job never waits for the answer.

When the user did ask what is installed or missing, or says yes to the offer, open the reply with one row per plugin: present or missing, where it comes from, what it changes, and **the install command itself** for each missing one. Then let them choose: both, one, or neither. Installing third-party code is the user's decision, so wait for a yes even if they asked you to move fast.

Tell them before they choose:
- Superpowers (`anthropics/claude-plugins-official`, by Jesse Vincent, MIT) adds a small set of skills and a hook at session start.
- ECC (`affaan-m/ECC`, by Affaan Mustafa, MIT) adds over 300 skills and hooks that run on tool calls. One of them can refuse the first command or edit until you state some facts. That is normal.

Commands, one at a time, in a terminal:

```
claude plugin install superpowers --marketplace anthropics/claude-plugins-official
claude plugin install ecc --marketplace affaan-m/ECC
```

Use the `--marketplace` form. On a clean machine `claude plugin install superpowers@claude-plugins-official` fails with `not_found`, because the marketplace has not been added yet.

If the CLI does not know `--marketplace`, or the user prefers to type inside Claude Code, each line is a separate prompt:

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin install superpowers@claude-plugins-official
/plugin marketplace add affaan-m/ECC
/plugin install ecc@ecc
```

## 3. Verify

Run `claude plugin list --json` again and check that the id is there with `"enabled": true`. Report an install as done only after that. New skills load in a new session.

If an install fails, show the error, do not retry in a loop, and continue with the fallback.

## 4. Without them

Write the decision in `PROCESS.md` under Companions (installed, declined or failed, with the date) so it is not asked again. Then start the stage. Each stage file has "Without it" steps for every companion skill.
