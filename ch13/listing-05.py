def gate(ctx: Context) -> None:
    """Check the run; record every result; stop if one fails."""
    p = DEFAULTS | ctx.params
    accept = set(ctx.conf.get("accept", []))
    landing = ctx.settings.data_dir / "landing"
    with connect(ctx.settings.dsn) as conn:
        results = counts(conn, ctx.run_id, p)
        broken = violations(conn, ctx.run_id)
        results.append(
            Result(
                "contract violations", "",
                len(broken), 0, not broken,
            )
        )
        now = profile(conn, ctx.run_id, landing)
        results += drift(conn, now, p)
        results += [  # measures: the next runs' baseline
            Result(name, scope, value, None, True)
            for (name, scope), value in now.items()
        ]
        store(conn, ctx.run_id, results, accept)
    failed = [
        r for r in results
        if not r.passed and r.name not in accept
    ]
    for r in failed:
        where = f" ({r.scope})" if r.scope else ""
        print(f"FAILED {r.name}{where}: "
              f"{r.value:.3g}, bound {r.bound}")
    if failed:
        raise QualityError(f"{len(failed)} checks failed")
    print(f"quality gate passed: {len(results)} results")
