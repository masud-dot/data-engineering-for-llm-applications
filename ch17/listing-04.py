def problem(prompt: str, completion: str) -> str | None:
    """Why an example must not be used, or None."""
    if not completion or len(completion) >= len(prompt):
        return "summary empty or not shorter than the note"
    if (
        set(words(completion))
        - set(words(prompt)) - FUNCTION_WORDS
    ):
        return "summary says what the note does not"
    text = f"{prompt}\n{completion}"
    if CALLER.search(text) or any(
        p.search(text) for p in PATTERNS.values()
    ):
        return "personal data"
    return None


def check(ctx: Context) -> None:
    """Reject failing examples in both stores,
    and repeated notes."""
    name, seen = str(ctx.params["name"]), set()
    rejected: Counter[str] = Counter()
    with connect(ctx.settings.dsn) as conn:
        version = latest(conn, name)
        # test examples first
        for table, column in STORES.items():
            sql = (
                f"SELECT example_id, prompt, {column} "
                f"FROM {table}"
            )
            rows = conn.execute(sql + MINE, (name, version))
            for eid, prompt, completion in rows.fetchall():
                note = " ".join(words(prompt))
                why = problem(prompt, completion) or (
                    "duplicate note" if note in seen else None
                )
                seen.add(note)
                if why:
                    rejected[why] += 1
                    args = (why, name, version, eid)
                    conn.execute(REJECT.format(table), args)
    print(
        f"{name} v{version}: "
        f"rejected {dict(rejected) or 'none'}"
    )
