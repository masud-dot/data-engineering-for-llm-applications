@dataclass(frozen=True)
class Check:
    name: str  # also the runbook's name
    ok: bool
    detail: str


def checks(conn: Conn) -> list[Check]:
    """One result for every target the data layer
    has promised."""
    found = [
        Check(
            "freshness", r["ok"],
            f"{n}: {r['lag']} of {r['target']}"
        )
        for n, r in lag().items()
    ]
    for name, t in tomllib.loads(LIMITS.read_text()).items():
        row = conn.execute(t["query"]).fetchone()
        value = row[0] if row else None
        ok = value is not None and value <= t["limit"]
        shown = "none" if value is None else f"{value:.0f}"
        detail = f"{shown} {t['unit']}; limit {t['limit']}"
        found.append(Check(name, ok, detail))
    return found
