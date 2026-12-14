@pytest.mark.chapter(11)
def test_day1_changes_and_deletions_reach_the_index(
    day0: Settings,
) -> None:
    done = apply_changes(
        day0.source_dsn, day0.data_dir, 1, CHANGES)
    assert run("r1") == 0
    assert compare()["match"]
    deleted = query(day0.dsn, "SELECT count(*) FROM tombstones")
    gone = ("claims_soft", "claims_hard", "files_removed")
    assert deleted == [sum(done[k] for k in gone)]


@pytest.mark.chapter(11)
def test_empty_landing_zone_deletes_nothing(
        day0: Settings) -> None:
    with connect(day0.dsn) as conn:
        before = index_hash(conn)
    shutil.rmtree(day0.data_dir / "landing")
    with pytest.raises(SourceGone, match="refusing to delete"):
        run("r1")
    with connect(day0.dsn) as conn:
        assert index_hash(conn) == before
