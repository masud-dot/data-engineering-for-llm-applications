def from_event(value: bytes | None) -> SourceItem | None:
    """One Debezium change event as a change to stage."""
    if value is None:
        return None  # Kafka tombstone, kept for compaction
    event = json.loads(value)
    if event["op"] == "d":
        return SourceItem(
            doc_key=f"claim:{event['before']['claim_id']}",
            op="delete",
            origin="claims",
            kind="record",
        )
    [record] = require(
        ClaimRecord, [event["after"]], "claim_id")
    return claim_item(record)
