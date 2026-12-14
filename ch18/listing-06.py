@pytest.mark.chapter(18)
def test_the_view_keeps_the_tool_contract(
    synced: Settings,
) -> None:
    with connect(synced.dsn) as conn:
        names = [n for (n,) in conn.execute(COLUMNS)]
    assert names == [*ClaimStatus.model_fields, "age"]


@pytest.mark.chapter(18)
def test_the_agent_reads_only_its_region(
    synced: Settings,
) -> None:
    assert status(synced.dsn, "CLM-00004") is not None
    assert status(synced.dsn, "CLM-00001") is None  # South
    with connect(synced.dsn) as conn:
        as_reader(conn, "north", "underwriter")
        assert (
            conn.execute(
                "SELECT * FROM agent.claims"
            ).fetchall()
            == []
        )


@pytest.mark.chapter(18)
def test_a_status_is_current_or_refused(
    synced: Settings,
) -> None:
    with connect(synced.source_dsn, vectors=False) as source:
        source.execute(SETTLE)
    before = status(synced.dsn, "CLM-00008")
    assert before is not None and before.status != "settled"
    with connect(synced.dsn) as conn:
        # as if the syncs had failed for a day
        conn.execute(AGE)
    with pytest.raises(StaleData):
        status(synced.dsn, "CLM-00008")
    assert pipeline(
        ["run", "claim_facts", "--run-id", "f1"]
    ) == 0
    after = status(synced.dsn, "CLM-00008")
    assert after is not None and after.status == "settled"
    assert not after.is_open and after.as_of > before.as_of
