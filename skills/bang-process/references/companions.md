# Companion plugins: check, offer, fall back

Bang-process calls single skills from two plugins. It works without them, with less detail.

| Plugin | Used for | Stages |
|---|---|---|
| Superpowers | brainstorming, planning, test-first coding, debugging, review | 1, 6 |
| ECC | product check, acceptance criteria, ADR, API, deployment, E2E, security, launch audit | 1-5, 7-9 |

## 1. Find out what is there

If `PROCESS.md` already records a decision about companions, respect it and skip this file.

Otherwise go by your list of available skills, then confirm with the command of the tool you are running in, if you can run commands:

| Tool | List | Switch on |
|---|---|---|
| Claude Code | `claude plugin list --json` | `claude plugin enable <id>` |
| Codex | `codex plugin list --json` | in Codex, `/plugins` |
| Antigravity | `agy plugin list --json` | `agy plugin enable <name>` |

Use only the row of your own tool. A plugin installed in one tool is not available in another.

| What you see | Meaning | Do |
|---|---|---|
| Skill names present | Ready | Continue |
| Plugin listed, `"enabled": true`, skills not in your list | Installed after this session started | Ask for a new session. Until then read `skills/<skill>/SKILL.md` in the plugin's install folder, if the list shows it |
| Plugin listed, `"enabled": false` | Switched off | Ask, then switch it on |
| Plugin not listed | Not installed | Step 2 |
| Command fails or is not allowed | Cannot confirm | Say so, treat the plugin as missing, step 2 |

The id may end in a different marketplace name (`superpowers@claude-plugins-official`, `superpowers@superpowers-dev`). Match on the part before `@`. Skill names may appear with or without the plugin prefix. One plugin can be missing while the other is present; report each one.

## 2. Offer once, after the work

Every time you mention a missing plugin, put its install command, from the list below, in that same reply. The user decides whether to run it.

- **The user asked what is installed or missing, or about setup:** open with one row per plugin: present or missing, where it comes from, what it changes, install command. Ask which they want: both, one, or neither. Then go on with the job.
- **Otherwise:** do the job first with the fallback steps. End the reply with the offer: which plugin is missing, what it would add in one line, and the command. The job never waits for the answer.

Installing third-party code is the user's decision, so do not run a command yourself until they say yes, even if they asked you to move fast.

Tell them before they choose:
- Superpowers (`obra/superpowers`, by Jesse Vincent, MIT; also in `anthropics/claude-plugins-official`) adds a small set of skills. In Claude Code it also adds a hook at session start.
- ECC (`affaan-m/ECC`, by Affaan Mustafa, MIT) adds over 300 skills. In Claude Code it also adds hooks that run on tool calls, and one of them can refuse the first command or edit until you state some facts. That is normal.

Give the commands of the tool in use, one at a time, in a terminal.

**Claude Code**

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

**Codex**

```
codex plugin marketplace add obra/superpowers
codex plugin add superpowers@superpowers-dev
codex plugin marketplace add affaan-m/ECC
codex plugin add ecc@ecc
```

**Antigravity**

```
agy plugin install https://github.com/obra/superpowers
agy plugin install https://github.com/affaan-m/ECC
```

## 3. Verify

Run the list command again and check that the plugin is there with `"enabled": true`. Report an install as done only after that. New skills load in a new session.

If an install fails, show the error, do not retry in a loop, and continue with the fallback.

## 4. Without them

Write the decision in `PROCESS.md` under Companions (installed, declined or failed, with the date) so it is not asked again. Then start the stage. Each stage file has "Without it" steps for every companion skill.
