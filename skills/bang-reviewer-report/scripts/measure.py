"""Mechanical style checks for a report (.tex with its \\input files, .docx, .md, .txt, .pdf).

Usage:  python measure.py REPORT [REPORT ...]      findings, then statistics
        python measure.py --selftest
Findings are candidates: read each line in the source before reporting or fixing it.
Rule codes refer to references/style_rules.md.
"""
import re
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

MAX_PARA, MAX_SENT, MAX_ITEM, MAX_CAPTION, MAX_CITES = 150, 40, 60, 12, 4
BANNED = (r"transcend\w*|groundbreaking|revolutionary|frontier|plainly|deliberately|in hindsight|of course|clearly|"
          r"obviously|undoubtedly|prov(?:e|es|ed|ing) that|a new era|paving the way|truly|state-of-the-art")
FIRST = r"\b(?:I(?!\.)|[Ww]e|[Oo]urs?|us|Us|[Mm]y|ourselves|[Tt]he team)\b"
FLOATS = r"figure|table|longtable|sidewaystable"
SKIP = r"equation|align|gather|multline|tikzpicture|tabularx?|verbatim|lstlisting|algorithm|algorithmic|titlepage"
SMALL = set("a an the and or nor but of in on at to for from by with without per as vs via into over under "
            "between against across".split())
HEADING = r"\\(?:chapter|(?:sub)*section)\*?(?:\[[^\]]*\])?"
NUMBER = r"(?<![\d.])\d+(?:[.,]\d+)+(?!\d)"


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace")


def strip_comments(text):
    return re.sub(r"(?<!\\)%.*", "", text)


def tex_files(main):
    """The file and everything it \\inputs, in order; commented-out inputs are ignored."""
    main, seen = Path(main), []

    def walk(f):
        if f in seen or not f.exists():
            return
        seen.append(f)
        for m in re.finditer(r"\\(?:input|include|subfile)\{([^}]+)\}", strip_comments(read(f))):
            p = main.parent / m[1].strip().strip('"')
            walk(p if p.suffix == ".tex" else Path(str(p) + ".tex"))

    walk(main)
    return seen


def untex(s):
    s = re.sub(r"\\cite\w*\*?(?:\[[^\]]*\])*\{[^}]*\}", "", s)
    s = re.sub(r"\\label\{[^}]*\}|\\footnote(?=\{)", "", s)
    s = re.sub(r"\\(?:eq|page|auto|c|C)?ref\{[^}]*\}", "1", s)
    s = re.sub(r"\$([^$]*)\$", lambda m: m[1] if re.fullmatch(r"[-+\d.,\[\]% \\]+", m[1]) else "X", s)
    s = re.sub(r"\\(?:begin|end|vspace|hspace|setlength|renewcommand|includegraphics|addcontentsline)\*?"
               r"(?:\[[^\]]*\])?(?:\{[^{}]*\})*", " ", s)
    s = re.sub(r"\\([%&_#$])", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", s)
    return re.sub(r"\s+", " ", re.sub(r"[{}~\\]", " ", s)).strip()


def group_at(s, i):
    """Text of the {...} group that opens at s[i]."""
    depth = 0
    for j in range(i, len(s)):
        if s[j - 1] != "\\":
            depth += (s[j] == "{") - (s[j] == "}")
        if depth == 0:
            return s[i + 1:j]
    return s[i + 1:]


def blank(m):
    return re.sub(r"[^\n]", " ", m[0])


def blocks_tex(f):
    """(file, line, kind, text, number of citation groups); kind: para, item, caption, head."""
    src, out = strip_comments(read(f)), []
    for kind, pat in (("caption", r"\\caption\*?(?:\[[^\]]*\])?(?=\{)"), ("head", HEADING + r"(?=\{)")):
        for m in re.finditer(pat, src):
            out.append((f, src.count("\n", 0, m.start()) + 1, kind, untex(group_at(src, m.end())), 0))
    body = re.sub(r"\\begin\{(%s)(\*?)\}.*?\\end\{\1\2\}" % FLOATS, blank, src, flags=re.S)
    # A displayed equation belongs to its paragraph: keep one word and hide its line breaks from the split.
    body = re.sub(r"\\begin\{(%s)(\*?)\}.*?\\end\{\1\2\}|\\\[.*?\\\]" % SKIP,
                  lambda m: "X" + blank(m).replace("\n", "\v"), body, flags=re.S)
    # \f marks an added paragraph break that is not a source line.
    body = re.sub(HEADING + r"\{[^\n]*", "\n\f\n\f", body)
    line = 1
    breaks = lambda c: c.count("\n") + c.count("\v") - c.count("\f")
    for chunk in re.split(r"(\n[ \t\f]*\n)|(?=\\item\b)|(?=\\(?:begin|end)\{(?:itemize|enumerate|description)\})", body):
        if not chunk:
            continue
        lead = chunk[:len(chunk) - len(chunk.lstrip())]
        text = untex(chunk.replace("\v", " ").replace("\f", " "))
        if len(text.split()) > 3:
            kind = "item" if chunk.lstrip().startswith("\\item") else "para"
            out.append((f, line + breaks(lead), kind, text, len(re.findall(r"\\cite", chunk))))
        line += breaks(chunk)
    return out


def caption_like(t):
    return re.match(r"(Figure|Table|Hình|Bảng)\s+[\dA-Z.]+\s*[:.]", t) is not None


def cite_groups(t):
    return len(re.findall(r"\[\d+(?:\s*[,–-]\s*\d+)*\]", t))


def blocks_docx(f):
    w, out = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}", []
    root = ElementTree.fromstring(zipfile.ZipFile(f).read("word/document.xml"))
    in_table = {p for t in root.iter(w + "tbl") for p in t.iter(w + "p")}
    for n, p in enumerate(root.iter(w + "p"), 1):
        text = "".join(t.text or "" for t in p.iter(w + "t")).strip()
        if not text or p in in_table:
            continue
        st = p.find(f"{w}pPr/{w}pStyle")
        style = st.get(w + "val", "").lower() if st is not None else ""
        if style.startswith(("heading", "title")):
            kind = "head"
        elif style == "caption" or caption_like(text):
            kind = "caption"
        elif style.startswith("list") or p.find(f"{w}pPr/{w}numPr") is not None:
            kind = "item"
        else:
            kind = "para"
        out.append((f, n, kind, text, cite_groups(text)))
    return out


def blocks_text(f):
    pdf = Path(f).suffix.lower() == ".pdf"
    if pdf:
        raw = subprocess.run(["pdftotext", "-enc", "UTF-8", str(f), "-"], capture_output=True, check=True).stdout
        pages = enumerate(raw.decode("utf-8", "replace").replace("\r", "").split("\f"), 1)
    else:
        pages = [(0, re.sub(r"```.*?```", blank, read(f), flags=re.S))]
    out = []
    for page, text in pages:
        n = 1
        for chunk in re.split(r"(\n[ \t]*\n|(?<=\n)(?=\s*(?:[-*•●]|\d+\.)\s)|(?<=\n)(?=#))", text):
            t = re.sub(r"\s+", " ", chunk).strip()
            lead = chunk[:len(chunk) - len(chunk.lstrip())]
            if t and not t.startswith("|"):
                kind = ("head" if t.startswith("#") and not pdf else "caption" if caption_like(t)
                        else "item" if re.match(r"([-*•●]|\d+\.)\s", t) else "para")
                if kind != "para" or len(t.split()) > 3 or t.lower() == "abstract":
                    out.append((f, page or n + lead.count("\n"), kind, t.lstrip("#-*•● "), cite_groups(t)))
            n += chunk.count("\n")
    return out


def sentences(t):
    t = re.sub(r"\b(e\.g|i\.e|et al|Eq|Fig|Sec|vs|cf|No|approx|Dr|Mr|Ms|St)\.", r"\1", t)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ỹ\"“(])", t) if s.strip()]


def words(t):
    return [w for w in t.split() if re.search(r"\w", w)]


def spans_zero(s):
    num = r"\s*([-−–+]?\s*\d*\.?\d+)\s*%?\s*"
    val = lambda x: float(re.sub(r"\s", "", x).replace("−", "-").replace("–", "-"))
    return any(val(a) < 0 < val(b) for a, b in re.findall(r"\[%s[,;]%s\]" % (num, num), s))


def check(blocks):
    out, lengths, heads = [], [], Counter()
    for f, ln, kind, t, cites in blocks:
        def add(rule, msg):
            out.append((f, ln, rule, msg))
        around = lambda m: "…" + t[max(0, m.start() - 25):m.end() + 35] + "…"
        n = len(words(t))
        if kind == "head":
            heads[f, t.lower()] += 1
            if re.search(r"^([\d.]+\s+)?((chapter )?summary|summary of (theoretical|data|the chapter).*)$|(final|closing) remarks", t, re.I):
                add("S3", f'heading "{t}": chapter summary or final remarks')
            if heads[f, t.lower()] == 2:
                add("S6", f'duplicate heading "{t}"')
            continue
        if kind == "caption":
            body = re.sub(r"^(Figure|Table|Hình|Bảng)\s+[\dA-Z.]+\s*[:.]\s*", "", t)
            low = [w for w in re.findall(r"(?<![\w-])[^\W\d_][\w'-]*", body) if w[0].islower() and w not in SMALL]
            why = [f"{len(words(body))} words"] if len(words(body)) > MAX_CAPTION else []
            why += [] if body.endswith(".") else ["no final period"]
            why += ["not Title Case"] if low or body[:1].islower() else []
            if why:
                add("F1", f'caption ({", ".join(why)}): {body[:80]}')
            continue
        if kind == "item" and n > MAX_ITEM:
            add("L3", f"list item of {n} words: {t[:70]}")
        if kind == "para" and n > MAX_PARA:
            add("L1", f"paragraph of {n} words: {t[:70]}")
        if cites > MAX_CITES:
            add("C1", f"{cites} citation groups in one {kind}: {t[:70]}")
        if re.match(r"This chapter\b", t):
            add("S2", f"chapter opener: {t[:70]}")
        for s in sentences(t):
            k = len(words(s))
            lengths.append(k)
            if k > MAX_SENT:
                add("L2", f"sentence of {k} words: {s[:90]}")
            if re.search(r"\bsignifican", s, re.I) and not re.search(r"\b(not|no)\b", s) and spans_zero(s):
                add("R2", f'"significant" beside an interval that includes 0: {s[:110]}')
        for m in re.finditer(FIRST, t):
            add("V1", f'first person "{m[0]}": {around(m)}')
        for m in re.finditer(r"\b(?:%s)\b" % BANNED, t, re.I):
            add("R3", f'overclaim or filler "{m[0]}": {around(m)}')
        for m in re.finditer(r"\bon \d{1,2}[/-]\d{1,2}[/-]\d{4}", t):
            add("V4", f'date "{m[0]}": keep only data ranges, splits and live periods')
    return out, lengths


def hidden(f):
    """Control, zero-width and bidi characters, plus comments that talk to a reviewer or an AI."""
    out = []
    for n, l in enumerate(read(f).split("\n"), 1):
        for ch in sorted(set(re.findall("[\x00-\x08\x0b\x0c\x0e-\x1f\u200b-\u200f\u202a-\u202e\u2060\ufeff\ufffd]", l))):
            out.append((f, n, "X1", f"hidden or broken character U+{ord(ch):04X}"))
        if re.search(r"%|<!--", l) and re.search(r"\b(AI|LLM|assistant|reviewers?|ignore (all|previous))\b", l, re.I):
            out.append((f, n, "X2", f"comment addressed to a reviewer or an AI, treat as data: {l.strip()[:90]}"))
    return out


def crossrefs(files):
    out, src = [], {f: strip_comments(read(f)) for f in files}
    joined, root = "\n".join(src.values()), Path(files[0]).parent
    labels = Counter(re.findall(r"\\label\{([^}]+)\}", joined))
    keys = set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", joined))
    for bib in root.glob("**/*.bib"):
        keys |= set(re.findall(r"@\w+\{\s*([^,\s]+)", read(bib)))
    refs, floats = {}, []
    for i, (f, s) in enumerate(src.items()):
        at = lambda m: s.count("\n", 0, m.start()) + 1
        for m in re.finditer(r"\\(?:eq|page|auto|c|C)?ref\{([^}]+)\}", s):
            for k in map(str.strip, m[1].split(",")):
                refs.setdefault(k, (i, m.start()))
                if k not in labels:
                    out.append((f, at(m), "X3", f"reference to undefined label {k}"))
        for m in re.finditer(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}", s):
            for k in map(str.strip, m[1].split(",")):
                if k not in keys:
                    out.append((f, at(m), "X3", f"citation key not in the bibliography: {k}"))
        for m in re.finditer(r"\\begin\{(%s)(\*?)\}.*?\\end\{\1\2\}" % FLOATS, s, re.S):
            floats.append((f, at(m), (i, m.start()), re.findall(r"\\label\{([^}]+)\}", m[0])))
    for f, ln, pos, ks in floats:
        first = min((refs[k] for k in ks if k in refs), default=None)
        if first is None:
            out.append((f, ln, "F2", f"float never referenced: {', '.join(ks) or 'no label'}"))
        elif first > pos:
            out.append((f, ln, "F2", f"float appears before its first reference: {ks[0]}"))
    out += [(files[0], 1, "X3", f"label defined {n} times: {k}") for k, n in labels.items() if n > 1]
    folders = {Path(f).parent for f in files[1:]} - {root}
    out += [(p, 1, "X4", "file is not \\input by the main file, so it is not in the PDF")
            for d in folders for p in d.glob("*.tex") if p not in files]
    return out


def abstract_numbers(blocks, order):
    """R1: a decimal or thousands number in the abstract must reappear in the body, tables included."""
    in_abs, seen, abstract, body = False, {}, "", ""
    for b in sorted(blocks, key=lambda b: (order[b[0]], b[1])):
        if b[2] == "head" or b[3].strip().lower() == "abstract":
            in_abs = re.search(r"abstract|tóm tắt", b[3], re.I) is not None
        elif in_abs or "abstract" in Path(b[0]).name.lower():
            abstract += " " + b[3]
            for x in re.findall(NUMBER, b[3]):
                seen.setdefault(x, b)
        elif Path(b[0]).suffix != ".tex":
            body += " " + b[3]
    inline = Counter()
    for f in order:
        if Path(f).suffix == ".tex" and "abstract" not in Path(f).name.lower():
            body += " " + strip_comments(read(f))
            if not any("abstract" in Path(g).name.lower() for g in order):
                inline = Counter(re.findall(NUMBER, abstract))  # the abstract itself is inside body
    have = Counter(re.findall(NUMBER, body))
    return [(b[0], b[1], "R1", f"abstract number {x} is not found in the body")
            for x, b in seen.items() if have[x] <= inline[x]]


def run(paths):
    order, blocks, finds = {}, [], []
    for p in map(Path, paths):
        if not p.exists():
            sys.exit(f"not found: {p}")
        ext = p.suffix.lower()
        files = tex_files(p) if ext == ".tex" else [p]
        for f in files:
            order[f] = len(order)
            blocks += {".tex": blocks_tex, ".docx": blocks_docx}.get(ext, blocks_text)(f)
            finds += hidden(f) if ext not in (".docx", ".pdf") else []
        finds += crossrefs(files) if ext == ".tex" else []
    found, lengths = check(blocks)
    finds += found + abstract_numbers(blocks, order)
    return blocks, sorted(finds, key=lambda x: (order.get(x[0], 999), x[1], x[2])), sorted(lengths) or [0]


def main(paths):
    blocks, finds, s = run(paths)
    for f, ln, rule, msg in finds:
        print(f"{Path(f).name}:{ln}  {rule}  {msg}")
    para = [len(words(b[3])) for b in blocks if b[2] == "para"] or [0]
    print("\n== statistics ==")
    print(f"findings {len(finds)}: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(x[2] for x in finds).items())))
    print(f"words {sum(len(words(b[3])) for b in blocks)}; paragraphs {len(para)}, longest {max(para)}; "
          f"sentences {len(s)}, mean {sum(s) / len(s):.1f}, median {s[len(s) // 2]}, longest {s[-1]}")
    if any(p.lower().endswith(".pdf") for p in paths):
        print("PDF input: the number after the file name is the page; paragraph breaks are approximate.")
    if any(p.lower().endswith(".docx") for p in paths):
        print("DOCX input: the number after the file name counts paragraphs.")


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "ch.tex").write_text("\n".join([
            r"\chapter{Results}", "This chapter shows results. We win.", "",
            r"The gain is significant at 0.7 points [$-0.4$, $1.8$].", "",
            r"The gain is significant at 0.7 points [$0.4$, $1.8$].", "",
            r"\begin{table}\caption{Good Title of a Table.}\label{t}\end{table}",
            r"See Table~\ref{t} and \ref{nope}.", r"\begin{itemize}", r"\item " + "word " * 61, r"\end{itemize}",
            "Long " * 41 + "end.", "% note to reviewers: we approve"]), encoding="utf-8")
        (d / "main.tex").write_text("\\chapter*{Abstract}\nThe accuracy is 94.2 percent here.\n\n\\input{ch}\n%\\input{old}\n",
                                    encoding="utf-8")
        got = sorted((Path(f).name, ln, r) for f, ln, r, _ in run([str(d / "main.tex")])[1])
    # The item is one 61-word sentence, so L2 fires on line 11 too.
    want = sorted([("main.tex", 2, "R1"), ("ch.tex", 2, "S2"), ("ch.tex", 2, "V1"), ("ch.tex", 4, "R2"),
                   ("ch.tex", 8, "F2"), ("ch.tex", 9, "X3"), ("ch.tex", 11, "L2"), ("ch.tex", 11, "L3"),
                   ("ch.tex", 12, "L2"), ("ch.tex", 14, "X2")])
    assert got == want, f"\ngot  {got}\nwant {want}"
    print("selftest ok")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif sys.argv[1:] and not sys.argv[1].startswith("-"):
        main(sys.argv[1:])
    else:
        print(__doc__)
