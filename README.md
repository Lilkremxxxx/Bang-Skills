# Bang-Skills

Three skills for [Claude Code](https://code.claude.com/docs) and Claude: two for writing, one for taking a product from idea to production.

| Skill | What it does |
|---|---|
| [Bang-Humanizer](skills/bang-humanizer/SKILL.md) | Rewrites text that sounds like AI so it reads naturally, in English or Vietnamese. Numbers, names, quotes and citations stay unchanged, and every rewritten sentence is checked against the source so no new claim slips in. |
| [Bang-Reviewer-Report](skills/bang-reviewer-report/SKILL.md) | Reviews, scores and fixes theses, capstone reports and paper drafts (`.tex`, `.docx`, `.md`; `.pdf` review only). A Python script finds mechanical faults; Claude judges the argument, evidence and structure. |
| [Bang-process](skills/bang-process/SKILL.md) | Guides a website, app or AI product through 11 stages, from idea to maintenance. Each stage ends at a gate that opens on evidence, and you make the decision. Progress is kept in `PROCESS.md`. |

## Install

In Claude Code, send these as two separate prompts:

```
/plugin marketplace add Lilkremxxxx/Bang-Skills
/plugin install bang-skills@bang-skills
```

Or copy one skill by hand (macOS, Linux):

```bash
git clone https://github.com/Lilkremxxxx/Bang-Skills.git
mkdir -p ~/.claude/skills && cp -r Bang-Skills/skills/bang-humanizer ~/.claude/skills/
```

On Windows (PowerShell):

```powershell
git clone https://github.com/Lilkremxxxx/Bang-Skills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse Bang-Skills\skills\bang-humanizer "$HOME\.claude\skills\"
```

Open a new session afterwards.

## Use

Installed as a plugin, the commands start with `bang-skills:`. Copied by hand, drop that prefix.

```
/bang-skills:bang-humanizer rewrite the Introduction in paper.docx, keep the academic tone
/bang-skills:bang-reviewer-report path/to/main.tex
/bang-skills:bang-process is this app ready to launch?
```

You can also just ask: "make this paragraph sound natural", "soát và sửa report này cho tôi", "app này lên production được chưa?".

Bang-Reviewer-Report needs Python 3.9 or newer. Reading PDFs also needs Poppler, and rebuilding LaTeX needs `latexmk` or `tectonic`. Check the script with `python scripts/measure.py --selftest` inside the skill folder.

### Companion plugins for Bang-process

Bang-process calls single skills from [Superpowers](https://github.com/obra/superpowers) (planning, test-first coding, review) and [ECC](https://github.com/affaan-m/ECC) (product check, security, E2E, launch audit). It checks whether they are installed, asks before installing anything, and falls back to its own shorter steps if you say no. To install them yourself:

```
claude plugin install superpowers --marketplace anthropics/claude-plugins-official
claude plugin install ecc --marketplace affaan-m/ECC
```

ECC adds more than 300 skills and hooks that run on tool calls, so read about it first. Open a new session afterwards.

## Tests

`evals/` holds the test scenarios for Bang-process. Run them with `claude plugin eval . --allow-tools Write --no-publish`; this uses your own Claude quota.

## Limits

- Bang-Humanizer does not promise to pass AI detectors. They disagree with each other and also flag human writing.
- The report rules were written for English AI theses at FPT University. For other reports, give Claude your own template or rubric as well.
- Bang-process guides Claude; it cannot block a bad release. Use CI and branch protection for that. Its stage list is a synthesis, not a published standard, and its Vietnamese law and app store notes were checked on 28 December 2026 and are not legal advice.
- Report scores are estimates. Read every change before you submit, and follow your school's rules on AI use.

## Sources and license

The pattern list in Bang-Humanizer is paraphrased from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Short example sentences in the report rules are quoted from two FPT University theses, UniGraspNet and FinSTAR, and marked as such.

[Apache License 2.0](LICENSE), except `skills/bang-humanizer/references/patterns.md`, which adapts that Wikipedia page and is under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
