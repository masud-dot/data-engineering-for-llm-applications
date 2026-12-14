PATTERNS = {  # identifiers with a fixed shape
    "email": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "phone": re.compile(
        r"(?:\+44\s?|\b0)7\d{3}\s?\d{3}\s?\d{3}\b"
    ),
}
CALLER = re.compile(
    r"\bCaller ([A-Z][\w'-]+(?: [A-Z][\w'-]+){1,2}) \("
)


def known_names(
    kind: str, path: Path | None, text: str
) -> set[str]:
    """Names the source states: the caller, the sender."""
    names = set(CALLER.findall(text))
    if kind == "eml" and path is not None:
        msg = email.message_from_bytes(
            path.read_bytes(), policy=default
        )
        names.add(parseaddr(str(msg["From"] or ""))[0])
    return {n for n in names if n}


def redact(
    text: str, names: set[str]
) -> tuple[str, Counter[str]]:
    """Replace each item with its kind; count the items."""
    found: Counter[str] = Counter()
    for kind, pattern in PATTERNS.items():
        text, n = pattern.subn(f"[{kind.upper()}]", text)
        found[kind] += n
    for name in sorted(names, key=len, reverse=True):
        text, n = re.subn(
            rf"\b{re.escape(name)}\b", "[NAME]", text
        )
        found["name"] += n
    return text, +found
