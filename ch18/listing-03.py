class ClaimStatus(BaseModel):
    """What the triage agent may know of a claim, and when."""

    max_age: ClassVar[timedelta] = timedelta(minutes=15)
    claim_id: str
    policy_id: str
    region: Region
    status: Literal["open", "assessing", "settled", "closed"]
    is_open: bool
    changed_at: datetime
    as_of: datetime


def as_reader(conn: Conn, region: str, role: str) -> None:
    """Read as the agent; its deployment, not the
    model, says who."""
    conn.execute("SET ROLE llmdata_reader")
    conn.execute(
        "SELECT set_config('llmdata.region', %s, false),"
        " set_config('llmdata.role', %s, false)",
        (region, role),
    )


def claim_status(
    conn: Conn, claim_id: str
) -> ClaimStatus | None:
    """None when the claim is unknown or not
    this reader's to see."""
    row = conn.execute(
        "SELECT claim_id, policy_id, region, status, is_open,"
        " changed_at, as_of, age FROM agent.claims"
        " WHERE claim_id = %s",
        (claim_id,),
    ).fetchone()
    if row is None:
        return None
    fresh(row[-1], ClaimStatus.max_age, f"claim {claim_id}")
    fields = zip(
        ClaimStatus.model_fields, row[:-1], strict=True
    )
    return ClaimStatus(**dict(fields))
