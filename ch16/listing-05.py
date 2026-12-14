STALE = (
    "SELECT count(*) FILTER (WHERE NOT EXISTS (SELECT 1"
    " FROM documents d WHERE (d.doc_key, d.version)"
    " = (i.doc_key, i.doc_version))), count(*)"
    " FROM evals.items i"
    " WHERE (i.name, i.version) = (%(n)s, %(v)s)"
)
LEAKED = (
    "SELECT count(*) FROM evals.items i"
    " WHERE (i.name, i.version) = (%(n)s, %(v)s) AND EXISTS ("
    " SELECT 1 FROM search_chunks c"
    " WHERE strpos(lower(c.text), lower(i.question)) > 0)"
)


def check(ctx: Context) -> None:
    """Refuse a set found in the index or too stale to score."""
    name = str(ctx.params["name"])
    default = ctx.params["max_stale"]
    bound = float(ctx.conf.get("max_stale", default))
    with connect(ctx.settings.dsn) as conn:
        args = {"n": name, "v": current(conn, name)}
        [(leaked,)] = conn.execute(LEAKED, args).fetchall()
        [(stale, size)] = conn.execute(STALE, args).fetchall()
    if leaked:
        raise LeakError(
            f"{leaked} questions of {name} are indexed"
        )
    if stale > bound * size:
        raise StaleError(
            f"{stale} of {size} items stale; rebuild"
        )
    print(
        f"{name} v{args['v']}: no leaks;"
        f" {stale} of {size} stale"
    )
