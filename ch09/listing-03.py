def guard(conn: Conn, model: str) -> None:
    """Refuse vectors from a model the index does not use."""
    live = {str(m) for (m,) in conn.execute(LIVE)}
    if live - {model}:
        raise RuntimeError(
            f"the index holds {sorted(live)}; "
            f"embedding with {model}"
            " needs a re-embed of every chunk (make reembed)"
        )
