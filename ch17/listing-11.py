@pytest.mark.chapter(17)
def test_each_claim_stays_in_one_split(
    indexed: Settings,
) -> None:
    assert run("summaries", "t1") == 0
    with connect(indexed.source_dsn, vectors=False) as conn:
        conn.execute(
            "UPDATE claims SET note = note || ' Revised.',"
            " updated_at = '2027-02-01 09:00Z'"
        )
    assert run("documents", "r1") == 0
    # every claim, new versions
    assert run("summaries", "t2") == 0
    # two versions of each claim
    rows = query(indexed.dsn, SPLITS)
    assert len(rows) == 20
    assert len({(key, split) for key, _, split in rows}) == 10


@pytest.mark.chapter(17)
def test_a_copied_test_note_never_reaches_training(
    indexed: Settings,
) -> None:
    with connect(indexed.source_dsn, vectors=False) as conn:
        conn.execute(COPY)  # CLM-00009 is a test claim
    assert run("documents", "r1") == 0
    assert run("summaries", "t1") == 0
    [(why,)] = query(indexed.dsn, REASON)
    assert why == "overlaps evaluation data"
    [(test,)] = query(
        indexed.dsn, "SELECT prompt FROM evals.examples"
    )
    out = indexed.data_dir / "datasets/summaries/v1"
    train = (out / "train.jsonl").read_text()
    assert not ngrams(train, 8) & ngrams(test, 8)
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["rejected"] == {
        "overlaps evaluation data": 1
    }
