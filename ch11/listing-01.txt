        mark: datetime | None = marks.get(
            "claims", (None, {}))[0]
        since = mark - OVERLAP if mark else None
        top = mark
        for record in claim_rows(
                ctx.settings.source_dsn, since):
            updated = record.updated_at
            top = max(top, updated) if top else updated
            item = claim_item(record)
            if item.op == "delete":
                if item.doc_key in known:
                    yield item
            elif (known.get(item.doc_key)
                  != item.content_hash[:16]):
                yield item
        self._pending["claims"] = (top, {})
