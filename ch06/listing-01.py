def clean_line(line: str) -> str:
    """Drop invisible characters, normalise, tidy the spaces."""
    kept = "".join(
        c  # categories C*: control, format, private, unassigned
        for c in line.replace("\t", " ")
        if unicodedata.category(c)[0] != "C"
    )
    return " ".join(unicodedata.normalize("NFKC", kept).split())


def clean_text(text: str, boilerplate: list[str]) -> str:
    rules = [re.compile(p, re.IGNORECASE) for p in boilerplate]
    out: list[str] = []
    for line in map(clean_line, text.splitlines()):
        if any(rule.match(line) for rule in rules):
            continue
        if line or (out and out[-1]):  # at most one blank line
            out.append(line)
    return "\n".join(out).strip()


def language(text: str) -> str:
    """ISO 639-1 code of the most likely language."""
    return str(py3langid.classify(text[:2000])[0])
