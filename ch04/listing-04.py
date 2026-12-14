class SnapshotSource:
    """Stages every document whose content differs
    from the index."""

    def __init__(self) -> None:
        self._pending: Pending = {}

    def changes(
        self, ctx: Context, conn: Conn
    ) -> Iterator[SourceItem]:
        known = versions(conn)
        manifest = file_manifest(ctx.settings.data_dir)
        for key, entry in manifest.items():
            if known.get(key) != entry[0][:16]:
                yield file_item(key, entry)
        files = {
            key: entry[0] for key, entry in manifest.items()
        }
        self._pending["files"] = (None, files)
        rows = claim_rows(
            ctx.settings.source_dsn, live_only=True
        )
        for record in rows:
            item = claim_item(record)
            if known.get(item.doc_key) != (
                item.content_hash[:16]
            ):
                yield item

    def pending(self) -> Pending:
        return self._pending
