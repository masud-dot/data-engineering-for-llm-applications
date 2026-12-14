def keep(archive: Path, digest: str, data: bytes) -> Path:
    """Store bytes once, under their own SHA-256,
    checked first."""
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError(
            f"content changed after ingestion: {digest}"
        )
    path = archive / digest[:2] / digest
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(f".{digest}.part")
        part.write_bytes(data)
        os.replace(part, path)  # appears only when complete
    return path


def run(ctx: Context) -> None:
    landing = ctx.settings.data_dir / "landing"
    archive = ctx.settings.data_dir / "archive"
    with connect(ctx.settings.dsn) as conn:
        conn.execute(IDENTIFY, (ctx.run_id,))
        chunks = conn.execute(NUMBER, (ctx.run_id,)).rowcount
        items = conn.execute(
            "SELECT content_hash, ref, raw FROM staged"
            " WHERE run_id = %s AND op = 'upsert'",
            (ctx.run_id,),
        ).fetchall()
        for digest, ref, raw in items:
            if ref:
                keep(
                    archive, digest,
                    (landing / ref).read_bytes()
                )
            else:
                keep(archive, digest, str(raw or "").encode())
        new = conn.execute(RECORD, (ctx.run_id,)).rowcount
    print(
        f"identified {chunks} chunks; "
        f"{new} new versions recorded"
    )
