@pytest.mark.chapter(7)
@given(document)
def test_chunks_fit_and_lose_nothing(text: str) -> None:
    pieces = chunk(text, SIZE, HEADINGS)
    assert all(len(p.text) <= SIZE for p in pieces)
    got = sum((units(p.text) for p in pieces), Counter[str]())
    assert got == units(text)  # every sentence and row, once
    for p in pieces:
        lines = p.text.splitlines()
        for i, line in enumerate(lines[1:], 1):
            above = lines[i - 1]
            if line[:1] == "|" and above[:1] != "|":
                nxt = lines[i + 1]
                assert nxt.startswith("| ---")  # header first


@pytest.mark.chapter(7)
def test_schedule_stays_whole_under_its_heading() -> None:
    doc = wording(random.Random(7), 2)
    text = clean_text("\n\n".join(truth(doc)), FOOTER)
    lines = text.splitlines()
    rows = [ln for ln in lines if ln.startswith("|")]
    pieces = chunk(text, 900, HEADINGS)
    holders = [p for p in pieces if rows[0] in p.text]
    assert [p.section for p in holders] == ["1. Cover"]
    assert all(row in holders[0].text for row in rows)
