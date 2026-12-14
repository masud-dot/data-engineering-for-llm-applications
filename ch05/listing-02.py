def markdown(rows: list[list[str | None]]) -> str:
    """Header row, a rule, then one line per data row."""
    lines = [
        "| " + " | ".join(c or "" for c in r) + " |"
        for r in rows
    ]
    rule = "|" + " --- |" * len(rows[0])
    return "\n".join([lines[0], rule, *lines[1:]])


def page_text(page: Page) -> str:
    """Lines outside tables, and each table where it sits."""
    tables = page.find_tables()
    rest: Page = page
    for table in tables:
        rest = rest.outside_bbox(table.bbox)
    blocks = [
        (ln["top"], ln["text"])
        for ln in rest.extract_text_lines()
    ]
    blocks += [
        (t.bbox[1], markdown(t.extract())) for t in tables
    ]
    return "\n".join(text for _, text in sorted(blocks))
