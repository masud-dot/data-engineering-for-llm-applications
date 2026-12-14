def run(ctx: Context) -> None:
    embedder = get(choose(ctx))
    model = model_id(embedder)
    batch = int(ctx.params.get("batch", 64))
    known, other = embedder.languages, Counter[str]()
    done = hits = 0
    with connect(ctx.settings.dsn) as conn:
        guard(conn, model)
        rows = conn.execute(
            UNEMBEDDED, (ctx.run_id,)
        ).fetchall()
        for start in range(0, len(rows), batch):
            part = rows[start : start + batch]
            texts = [text for _, _, text, _ in part]
            vectors, found = cached(
                conn, embedder, model, texts
            )
            pairs = zip(part, vectors, strict=True)
            values = [
                (vec, model, ctx.run_id, key, ordinal)
                for (key, ordinal, _, _), vec in pairs
            ]
            with conn.cursor() as cur:
                cur.executemany(UPDATE, values)
            conn.commit()  # a retry resumes after this batch
            done, hits = done + len(part), hits + found
            if known:  # count text the model was not trained on
                other.update(
                    x[3] for x in part if x[3] not in known
                )
    print(
        f"embedded {done} chunks with {model}; "
        f"{hits} from the cache"
    )
    if other:
        print(f"outside the model's languages: {dict(other)}")
