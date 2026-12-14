@pytest.mark.chapter(10)
def test_search_keeps_to_region_and_role(
    landed: Settings,
) -> None:
    publish(landed)
    with connect(landed.dsn) as conn:
        probe = vector(conn, GUIDE)

        def found(region: str, role: str) -> list[str]:
            rows = conn.execute(
                "SELECT doc_key FROM search(%s, %s, %s, 50)",
                (probe, region, role),
            )
            return [str(r[0]) for r in rows]

        assert found("south", "underwriter")[0] == GUIDE
        assert GUIDE not in found("north", "underwriter")
        assert GUIDE not in found("south", "claims")


@pytest.mark.chapter(10)
def test_strict_filters_still_fill_k(landed: Settings) -> None:
    publish(landed)
    with connect(landed.dsn) as conn:
        # use the HNSW index
        conn.execute("SET enable_seqscan = off")
        conn.execute(
            "SET hnsw.ef_search = 1"
        )  # one candidate per step
        allowed = conn.execute(
            "SELECT count(*) FROM search_chunks"
            " WHERE region = 'south' AND 'claims' = ANY (roles)"
        ).fetchone()
        assert allowed is not None and allowed[0] > 1
        rows = conn.execute(
            "SELECT * FROM search(%s, 'south', 'claims', %s)",
            (vector(conn, GUIDE), allowed[0]),
        ).fetchall()
        assert len(rows) == allowed[0]
