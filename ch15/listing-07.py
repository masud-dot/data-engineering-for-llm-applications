@pytest.mark.chapter(15)
def test_no_chunk_holds_a_customer_detail(
    day0: Settings,
) -> None:
    texts = query(day0.dsn, "SELECT text FROM chunks")
    assert texts and not [
        t for t in texts if PEOPLE.search(t)
    ]


@pytest.mark.chapter(15)
def test_database_checks_access_on_every_chunk(
    day0: Settings,
) -> None:
    with connect(day0.dsn) as conn:
        [vector] = conn.execute(
            "SELECT embedding FROM chunks LIMIT 1"
        )
        as_reader(conn, None, None)
        assert conn.execute(
            "SELECT count(*) FROM chunks"
        ).fetchone() == (0,)
    with connect(day0.dsn) as conn:
        as_reader(conn, "north", "underwriter")
        seen = conn.execute(
            "SELECT region, roles FROM chunks"
        ).fetchall()
        assert seen and all(
            r == "north" and "underwriter" in roles
            for r, roles in seen
        )
        found = conn.execute(
            "SELECT count(*)"
            " FROM search(%s, 'south', 'claims', 5)",
            (vector[0],),
        ).fetchone()
        assert found == (0,)  # arguments cannot widen access
