def score(ctx: Context) -> None:
    """Recall at k and mean reciprocal rank over live items."""
    name, k = str(ctx.params["name"]), int(ctx.params["k"])
    embedder = get(choose(ctx))
    model = model_id(embedder)
    with connect(ctx.settings.dsn) as conn:
        made = {str(m) for (m,) in conn.execute(MODELS)}
        if made != {model}:
            raise RuntimeError(
                f"index vectors are {made}, not {model}"
            )
        version = current(conn, name)
        items = conn.execute(LIVE, (name, version)).fetchall()
        vectors = embedder.embed([item[1] for item in items])
        ranks = [
            rank(conn, v, i, k)
            for v, i in zip(vectors, items, strict=True)
        ]
        n = len(ranks) or 1
        r: dict[str, Any] = {
            "name": name, "v": version, "k": k
        }
        r["done"], r["model"] = len(ranks), model
        r["recall"] = sum(x > 0 for x in ranks) / n
        r["mrr"] = sum(1 / x for x in ranks if x) / n
        r["misses"] = [
            i[0]
            for i, x in zip(items, ranks, strict=True)
            if not x
        ]
        r["built"] = index_hash(conn)[0][:12]
        conn.execute(SAVE, r)
    print(
        f"{name} v{version}: recall@{k} {r['recall']:.2f},"
        f" MRR {r['mrr']:.2f} over {n} items"
    )
