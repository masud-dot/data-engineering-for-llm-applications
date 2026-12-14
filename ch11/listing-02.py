        removed = sorted(set(before) - set(current))
        guard("landing zone", len(before),
              len(removed), limit(ctx))
        for key, entry in current.items():
            digest = entry[0]
            if (
                before.get(key) != digest
                and known.get(key) != digest[:16]
            ):
                yield file_item(key, entry)
        for key in removed:
            if key in known:
                origin = cast(Origin, key[5:].split("/", 1)[0])
                yield SourceItem(
                    doc_key=key,
                    op="delete",
                    origin=origin,
                    kind=KINDS[origin],
                )
