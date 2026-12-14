def split_of(doc_key: str) -> str:
    """The claim decides the split, so its versions
    stay together."""
    number = int(
        hashlib.sha256(doc_key.encode()).hexdigest(), 16
    )
    return {0: "test", 1: "validation"}.get(
        number % 10, "train"
    )


def build(ctx: Context) -> None:
    """A new version: published claim notes,
    split and labelled."""
    name = str(ctx.params["name"])
    teacher = get(ctx.params["teacher"])
    found: Counter[str] = Counter()
    with connect(ctx.settings.dsn) as conn:
        version = (latest(conn, name) or 0) + 1
        built = index_hash(conn)[0][:12]
        conn.execute(
            ADD_SET, (name, version, built, teacher.id)
        )
        for key, doc_version, note in conn.execute(
            NOTES
        ).fetchall():
            split = split_of(key)
            row = {"n": name, "v": version, "split": split}
            row |= {
                "key": key, "dv": doc_version, "prompt": note
            }
            row["id"] = (
                hashlib.sha256(key.encode()).hexdigest()[:12]
            )
            row["completion"] = teacher.summarise(note)
            table = TO_TEST if split == "test" else TO_TRAIN
            conn.execute(table, row)
            found[split] += 1
    print(f"{name} v{version}: {dict(sorted(found.items()))}")
