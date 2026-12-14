ADD_SET = (
    "INSERT INTO evals.sets (name, version, digest, items,"
    " built_from) VALUES (%s, %s, %s, %s, %s)"
)
ADD_ITEM = (
    "INSERT INTO evals.items VALUES (%(n)s, %(v)s, %(id)s,"
    " %(question)s, %(region)s, %(role)s, %(evidence)s,"
    " %(doc_key)s, %(doc_version)s)"
)


def digest(data: object) -> str:
    text = json.dumps(data, sort_keys=True).encode()
    return hashlib.sha256(text).hexdigest()


def build(ctx: Context) -> None:
    """Create version 1, or a new one when asked to rebuild."""
    name = str(ctx.params["name"])
    with connect(ctx.settings.dsn) as conn:
        latest = current(conn, name)
        if latest and not ctx.conf.get("rebuild"):
            print(f"{name} v{latest} kept; rebuild to redraw")
            return
        pool = candidates(conn)
        rng = random.Random(int(ctx.params["seed"]))
        size = min(int(ctx.params["size"]), len(pool))
        items = sorted(rng.sample(pool, size), key=digest)
        version = (latest or 0) + 1
        built = index_hash(conn)[0][:12]
        conn.execute(
            ADD_SET,
            (name, version, digest(items)[:16], size, built),
        )
        for item in items:
            ids = {
                "n": name,
                "v": version,
                "id": digest(item)[:12],
            }
            conn.execute(ADD_ITEM, item | ids)
    print(
        f"{name} v{version}: {size} items"
        f" from {len(pool)} candidates"
    )
