@pytest.mark.chapter(13)
def test_parser_that_halves_text_publishes_nothing(
    day0: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    with connect(day0.dsn) as conn:
        before = index_hash(conn)
    pages = PlumberParser.pages

    def halved(self: PlumberParser, path: Path) -> list[str]:
        return [t[: len(t) // 2] for t in pages(self, path)]

    monkeypatch.setattr(PlumberParser, "pages", halved)
    query(day0.dsn,
          "UPDATE ledger SET code = 'old' RETURNING 1")
    backfill = {"backfill": {"origin": "wordings"}}
    monkeypatch.setenv("LLMDATA_CONF", json.dumps(backfill))
    with pytest.raises(QualityError):
        run("b1")
    with connect(day0.dsn) as conn:
        assert index_hash(conn) == before
    assert query(day0.dsn, FAILED, "b1") == [
        "documents that lost text "
    ]
