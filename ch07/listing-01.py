@dataclass(frozen=True)
class Block:
    kind: str  # "table" or "prose"
    text: str


def structure(
    text: str, heading: re.Pattern[str]
) -> tuple[str, list[Section]]:
    """The context header, then each heading with its blocks."""
    lines = text.splitlines()
    first = next(
        (i for i, ln in enumerate(lines) if heading.match(ln)),
        1,
    )
    sections: list[Section] = [("", [])]
    prev = ""  # the kind of the line before, or "" after a gap
    for line in lines[first:]:
        blocks = sections[-1][1]
        kind = "table" if line.startswith("|") else "prose"
        if heading.match(line):
            sections.append((line, []))
            prev = ""
        elif not line:
            prev = ""
        elif kind == prev:
            joint = "\n" if kind == "table" else " "
            text = blocks[-1].text + joint + line
            blocks[-1] = Block(kind, text)
        else:
            blocks.append(Block(kind, line))
            prev = kind
    head = "\n".join(lines[:first])
    return head, [s for s in sections if s[0] or s[1]]
