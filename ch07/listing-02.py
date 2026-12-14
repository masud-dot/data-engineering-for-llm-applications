def pack(
    items: list[str], budget: int, joint: str
) -> list[str]:
    """Join items in order into parts within the budget."""
    parts: list[str] = []
    for item in items:
        room = budget - len(joint) - len(item)
        if parts and len(parts[-1]) <= room:
            parts[-1] += joint + item
        elif len(item) > budget and "\n" not in item:
            # one long sentence
            parts += textwrap.wrap(item, budget)
        else:
            parts.append(item)
    return parts


def split(block: Block, budget: int) -> list[str]:
    """A block that fits, or parts that fit, with whole rows."""
    if len(block.text) <= budget:
        return [block.text]
    if block.kind == "prose":
        return pack(SENTENCE.split(block.text), budget, " ")
    header, rule, *rows = block.text.split("\n")
    parts = [[header, rule]]
    for row in rows:
        width = len("\n".join([*parts[-1], row]))
        if width > budget and len(parts[-1]) > 2:
            # repeat the header row
            parts.append([header, rule])
        parts[-1].append(row)
    return ["\n".join(part) for part in parts]
