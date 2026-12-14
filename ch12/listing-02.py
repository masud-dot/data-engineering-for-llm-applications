def open_run(ctx: Context) -> None:
    """Record this run; abandon unfinished runs."""
    scope = ctx.conf.get("backfill")
    with connect(ctx.settings.dsn) as conn:
        stale = [
            str(r)
            for (r,) in conn.execute(
                "UPDATE ledger SET status = 'abandoned',"
                " finished_at = now() WHERE pipeline = %s"
                " AND status = 'running' AND run_id <> %s"
                " RETURNING run_id",
                (ctx.pipeline, ctx.run_id),
            )
        ]
        drop_staged(conn, stale)  # checkpoints never moved
        conn.execute(
            "INSERT INTO ledger (run_id, pipeline, status,"
            " kind, code, scope)"
            " VALUES (%s, %s, 'running', %s, %s, %s)"
            " ON CONFLICT (run_id) DO UPDATE SET"
            " status = 'running', code = EXCLUDED.code",
            (
                ctx.run_id,
                ctx.pipeline,
                "incremental" if scope is None else "backfill",
                fingerprint(ctx.settings.pipelines_dir),
                Jsonb(scope or {}),
            ),
        )
    print(f"run {ctx.run_id} open; abandoned {stale or 'none'}")
