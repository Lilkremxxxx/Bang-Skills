# Bang-Skills

Two writing skills for [Claude Code](https://code.claude.com/docs) and Claude.

| Skill | What it does |
|---|---|
| [Bang-Humanizer](skills/bang-humanizer/SKILL.md) | Rewrites text that sounds like AI so it reads naturally, in English or Vietnamese. Numbers, names, quotes and citations stay unchanged, and every rewritten sentence is checked against the source so no new claim slips in. |
| [Bang-Reviewer-Report](skills/bang-reviewer-report/SKILL.md) | Reviews, scores and fixes theses, capstone reports and paper drafts (`.tex`, `.docx`, `.md`; `.pdf` review only). A Python script finds mechanical faults; Claude judges the argument, evidence and structure. |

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
```

You can also just ask: "make this paragraph sound natural", "soát và sửa report này cho tôi".

Bang-Reviewer-Report needs Python 3.9 or newer. Reading PDFs also needs Poppler, and rebuilding LaTeX needs `latexmk` or `tectonic`. Check the script with `python scripts/measure.py --selftest` inside the skill folder.

## Limits

- Bang-Humanizer does not promise to pass AI detectors. They disagree with each other and also flag human writing.
- The report rules were written for English AI theses at FPT University. For other reports, give Claude your own template or rubric as well.
- Scores are estimates. Read every change before you submit, and follow your school's rules on AI use.

## Sources and license

The pattern list in Bang-Humanizer is paraphrased from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Short example sentences in the report rules are quoted from two FPT University theses, UniGraspNet and FinSTAR, and marked as such.

[Apache License 2.0](LICENSE), except `skills/bang-humanizer/references/patterns.md`, which adapts that Wikipedia page and is under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
