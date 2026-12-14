@pytest.mark.chapter(12)
def test_failed_run_changes_nothing_until_resumed(
    day1: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    before = state(day1)
    with monkeypatch.context() as m:
        m.setattr(Context, "pause_point", crash)
        with pytest.raises(RuntimeError):
            run("r1")
    assert state(day1) == before
    status = "SELECT status FROM ledger WHERE run_id = %s"
    assert query(day1.dsn, status, "r1") == ["running"]
    assert run("r1") == 0  # resume: the same run ID
    assert query(day1.dsn, status, "r1") == ["succeeded"]
    assert compare()["match"]


@pytest.mark.chapter(12)
def test_new_run_abandons_an_unfinished_one(
    day1: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    with monkeypatch.context() as m:
        m.setattr(Context, "pause_point", crash)
        with pytest.raises(RuntimeError):
            run("r1")
    assert run("r2") == 0
    assert query(
        day1.dsn,
        "SELECT status FROM ledger WHERE run_id = 'r1'"
    ) == ["abandoned"]
    assert query(
        day1.dsn,
        "SELECT count(*) FROM staged WHERE run_id = 'r1'"
    ) == [0]
    with pytest.raises(RuntimeError, match="not published"):
        pipeline(
            ["stage", "documents", "90-commit",
             "--run-id", "r1"]
        )
    assert compare()["match"]
