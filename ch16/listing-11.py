@pytest.mark.chapter(16)
def test_questions_in_the_index_stop_scoring(
    indexed: Settings,
) -> None:
    assert run("eval_sets", "e1") == 0
    page = "".join(
        f"<p>{q} {e}</p>" for q, e in query(indexed.dsn, ITEMS)
    )
    faq = indexed.data_dir / "landing/guidelines/north/FAQ.html"
    faq.write_text(f"<h1>Schedule questions</h1>{page}")
    assert run("documents", "r1") == 0
    with pytest.raises(LeakError):
        run("eval_sets", "e2")


@pytest.mark.chapter(16)
def test_a_revised_wording_needs_a_new_version(
    indexed: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert run("eval_sets", "e1") == 0
    [(key,)] = query(
        indexed.dsn, "SELECT min(doc_key) FROM evals.items"
    )
    path = indexed.data_dir / "landing" / key.split(":", 1)[1]
    path.write_bytes(path.read_bytes() + b"\n% revised\n")
    assert run("documents", "r1") == 0
    with pytest.raises(StaleError):  # 5 of 10 items are stale
        run("eval_sets", "e2")
    monkeypatch.setenv("LLMDATA_CONF", '{"rebuild": true}')
    assert run("eval_sets", "e3") == 0
    assert query(indexed.dsn, SCORES) == [(1, 0), (2, 0)]
