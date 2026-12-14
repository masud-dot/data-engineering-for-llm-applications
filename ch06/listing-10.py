@pytest.mark.chapter(6)
@given(st.text())
def test_cleaning_twice_changes_nothing(text: str) -> None:
    once = clean_text(text, RULES)
    assert clean_text(once, RULES) == once


@pytest.mark.chapter(6)
@given(st.text())
def test_cleaned_text_is_tidy(text: str) -> None:
    out = clean_text(text, RULES)
    assert unicodedata.is_normalized("NFKC", out)
    assert "\n\n\n" not in out
    for line in out.split("\n"):
        assert line == " ".join(line.split())
        assert all(
            unicodedata.category(c)[0] != "C" for c in line
        )
        assert not re.match(RULES[0], line, re.IGNORECASE)


@pytest.mark.chapter(6)
@given(st.text(), st.text())
def test_similarity_is_symmetric(a: str, b: str) -> None:
    sig_a, sig_b = signature(a), signature(b)
    assert similarity(sig_a, sig_a) == 1.0
    assert similarity(sig_a, sig_b) == similarity(sig_b, sig_a)
