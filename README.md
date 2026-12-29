<div align="center">

# Bang-Skills

**Three skills for AI coding agents: write like a person, fix a thesis, ship a product.**

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
![Claude Code](https://img.shields.io/badge/Claude%20Code-supported-d97757)
![Codex](https://img.shields.io/badge/Codex-supported-10a37f)
![Antigravity](https://img.shields.io/badge/Antigravity-supported-4285f4)

[Skills](#skills) · [Install](#install) · [Use](#use) · [Bang-process](#how-bang-process-works) · [Limits](#limits)

</div>

## Skills

| Skill | Use it to | What you get |
|---|---|---|
| ✍️ [**Bang-Humanizer**](skills/bang-humanizer/SKILL.md) | Rewrite text that sounds like AI, in English or Vietnamese | Natural text with every number, name, quote and citation unchanged |
| 📄 [**Bang-Reviewer-Report**](skills/bang-reviewer-report/SKILL.md) | Check a thesis, capstone report or paper draft (`.tex`, `.docx`, `.md`; `.pdf` review only) | A score, a list of faults and a corrected copy |
| 🚀 [**Bang-process**](skills/bang-process/SKILL.md) | Take a website, app or AI product from idea to maintenance | The current stage, what is missing, and the next action, kept in `PROCESS.md` |

All three answer in your language.

## Install

Pick your tool, run the commands in a terminal, then open a new session.

### Claude Code

```bash
claude plugin marketplace add Lilkremxxxx/Bang-Skills
claude plugin install bang-skills@bang-skills
```

### Codex

```bash
codex plugin marketplace add Lilkremxxxx/Bang-Skills
codex plugin add bang-skills@bang-skills
```

### Antigravity

```bash
agy plugin install https://github.com/Lilkremxxxx/Bang-Skills
```

<details>
<summary><b>Update to the latest version</b></summary>

| Tool | Commands |
|---|---|
| Claude Code | `claude plugin marketplace update bang-skills`, then `claude plugin update bang-skills@bang-skills` |
| Codex | `codex plugin marketplace upgrade bang-skills`, then `codex plugin add bang-skills@bang-skills` |
| Antigravity | Run the install command again |

</details>

<details>
<summary><b>Copy a single skill by hand</b></summary>

Clone the repository, then copy the skill's folder into your tool's skills folder. For Claude Code that is `~/.claude/skills/`.

macOS, Linux:

```bash
git clone https://github.com/Lilkremxxxx/Bang-Skills.git
mkdir -p ~/.claude/skills && cp -r Bang-Skills/skills/bang-humanizer ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/Lilkremxxxx/Bang-Skills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse Bang-Skills\skills\bang-humanizer "$HOME\.claude\skills\"
```

</details>

## Use

Name the skill in your request. This works in all three tools:

> Use **bang-humanizer** to rewrite the Introduction in paper.docx, keep the academic tone.
>
> Use **bang-reviewer-report** on path/to/main.tex.
>
> Dùng **bang-process**: app này lên production được chưa?

In Claude Code you can also type the command, for example `/bang-skills:bang-process is this app ready to launch?`

**Bang-Reviewer-Report** needs Python 3.9 or newer. Reading PDFs also needs Poppler, and rebuilding LaTeX needs `latexmk` or `tectonic`.

## How Bang-process works

Eleven stages, each closed by a gate. A gate opens on evidence, and you make the decision. At the four red gates the agent stops and waits for you.

```mermaid
flowchart LR
    A[1 Discovery]:::stop --> B[2 Requirements] --> C[3 UX/UI]:::stop --> D[4 Architecture]
    D --> E[5 Foundation] --> F[6 Build] --> G[7 Testing]:::stop --> H[8 Ready to operate]:::stop
    H --> I[9 Release] --> J[10 Monitoring] --> K[11 Maintenance]
    K -. next version .-> A
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#611a15
```

A few of the questions it asks before a launch: was a backup ever restored, was a rollback tried, can one user read another user's data, does an alert reach your phone?

### Optional companions

Bang-process gets more detailed help from two other plugins: [Superpowers](https://github.com/obra/superpowers) for planning, test-first coding and review, and [ECC](https://github.com/affaan-m/ECC) for product checks, security, E2E tests and launch audits. **It works without them.** It uses its own shorter steps and asks before installing anything.

<details>
<summary><b>Install the companions yourself</b></summary>

ECC adds more than 300 skills. In Claude Code it also adds hooks that run on tool calls, so read about it first.

**Claude Code**

```bash
claude plugin install superpowers --marketplace anthropics/claude-plugins-official
claude plugin install ecc --marketplace affaan-m/ECC
```

**Codex**

```bash
codex plugin marketplace add obra/superpowers
codex plugin add superpowers@superpowers-dev
codex plugin marketplace add affaan-m/ECC
codex plugin add ecc@ecc
```

**Antigravity**

```bash
agy plugin install https://github.com/obra/superpowers
agy plugin install https://github.com/affaan-m/ECC
```

</details>

## Limits

- **Bang-Humanizer** does not promise to pass AI detectors. They disagree with each other and also flag human writing.
- **Bang-Reviewer-Report** was written for English AI theses at FPT University. For other reports, supply your own template or rubric. Scores are estimates: read every change before you submit, and follow your school's rules on AI use.
- **Bang-process** guides the agent; it cannot block a bad release. Use CI and branch protection for that. Its stage list is a synthesis, not a published standard. Its notes on Vietnamese law and app stores were checked on 28 December 2026 and are not legal advice.

## Tests

Checked on 29 December 2026, on Windows 11:

| Tool | Install from GitHub | Bang-process in a real session |
|---|---|---|
| Claude Code 2.1.299 | ✅ | ✅ 11 scenarios, 36 of 36 runs passed |
| Codex CLI 0.162.1 | ✅ | ✅ spot check, 5 scenarios, one run each |
| Antigravity CLI 1.4.2 | ✅ | Not tested yet |

These scenarios were also used to tune the skill, so they show that it behaves as designed, not that it beats an agent without it.

Run the Bang-process scenarios in `evals/` with `claude plugin eval . --allow-tools Write --no-publish`; this uses your own Claude quota. Check the report script with `python scripts/measure.py --selftest` inside its skill folder.

## Sources and license

The pattern list in Bang-Humanizer is paraphrased from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Short example sentences in the report rules are quoted from two FPT University theses, UniGraspNet and FinSTAR, and marked as such.

[Apache License 2.0](LICENSE), except `skills/bang-humanizer/references/patterns.md`, which adapts that Wikipedia page and is under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
