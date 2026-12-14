def run(ctx: Context) -> None:
    rules = [str(p) for p in ctx.params.get("boilerplate", [])]
    origins = [str(o) for o in ctx.params.get("dedupe", [])]
    threshold = float(ctx.params.get("threshold", 0.8))
    edition = re.compile(str(ctx.params.get("edition", "(?!)")))
    done: dict[str, tuple[str, dict[str, Any]]] = {}
    new: list[Doc] = []
    with connect(ctx.settings.dsn) as conn:
        for key, origin, digest, parsed, meta in conn.execute(
            ROWS, (ctx.run_id,)
        ):
            text = clean_text(parsed or "", rules)
            meta = {
                k: v
                for k, v in meta.items() if k not in DERIVED
            }
            meta["language"] = language(text)
            if found := edition.search(text):
                meta["edition"] = found.group(1)
            if origin in origins:
                sig = meta["minhash"] = signature(text)
                where = scope(origin, meta)
                new.append(Doc(key, digest[:16], where, sig))
            done[key] = (text, meta)
        known = indexed(conn, origins, set(done))
        twins = duplicates(new, known, threshold)
        for key, twin in twins.items():
            copied = {
                "doc_key": twin.key, "version": twin.version
            }
            done[key][1]["duplicate_of"] = copied
        for key, (text, meta) in done.items():
            conn.execute(
                SAVE, (text, Jsonb(meta), ctx.run_id, key)
            )
    langs = Counter(
        meta["language"] for _, meta in done.values()
    )
    print(
        f"cleaned {len(done)} documents; "
        f"languages {dict(langs)}"
    )
    print(f"near-duplicates marked: {len(twins)}")
