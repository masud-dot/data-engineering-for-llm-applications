@dataclass(frozen=True)
class Piece:
    section: str  # the heading this chunk falls under, or ""
    text: str  # header, heading and body: what is embedded


def chunk(
    text: str, size: int, heading: re.Pattern[str]
) -> list[Piece]:
    """Chunks that never cross a heading or cut a table row."""
    head, sections = structure(text, heading)
    pieces: list[Piece] = []
    for title, blocks in sections or [("", [])]:
        context = "\n".join(filter(None, (head, title)))
        budget = size - len(context) - 2
        parts = [p for b in blocks for p in split(b, budget)]
        for body in pack(parts, budget, "\n\n") or [""]:
            pieces.append(
                Piece(title, f"{context}\n\n{body}".strip())
            )
    return [p for p in pieces if p.text]
