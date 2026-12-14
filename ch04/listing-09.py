def ingest_run(
    cfg: Settings, run_id: str
) -> list[tuple[str, str]]:
    ingest.run(Context(run_id, "documents", "10-ingest", cfg))
    with connect(cfg.dsn) as conn:
        rows = conn.execute(
            "SELECT doc_key, content_hash FROM staged"
            " WHERE run_id = %s ORDER BY doc_key",
            (run_id,),
        )
        return [(str(key), str(digest)) for key, digest in rows]


def publish(cfg: Settings, run_id: str) -> None:
    """Record staged versions as indexed, as Chapter 10 will."""
    with connect(cfg.dsn) as conn:
        conn.execute(
            "INSERT INTO documents (doc_key, doc_id, version,"
            " origin, run_id) SELECT doc_key, doc_key,"
            " left(content_hash, 16), origin, run_id"
            " FROM staged WHERE run_id = %s",
            (run_id,),
        )


@pytest.mark.chapter(4)
def test_replay_stages_same_rows(landed: Settings) -> None:
    first = ingest_run(landed, "r1")
    assert len(first) == 21  # 11 landed files and 10 claims
    assert ingest_run(landed, "r1") == first


@pytest.mark.chapter(4)
def test_published_docs_not_restaged(landed: Settings) -> None:
    ingest_run(landed, "r1")
    publish(landed, "r1")
    assert ingest_run(landed, "r2") == []
