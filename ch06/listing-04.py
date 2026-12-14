@dataclass(frozen=True)
class Doc:
    key: str
    version: str
    # origin, region and roles; copies never cross it
    scope: str
    sig: list[int]


def duplicates(
    new: list[Doc], known: list[Doc], threshold: float
) -> dict[str, Doc]:
    """Map each new document that copies an earlier one
    to it."""
    seen: dict[str, list[Doc]] = {}
    for doc in known:
        seen.setdefault(doc.scope, []).append(doc)
    found: dict[str, Doc] = {}
    for doc in sorted(new, key=lambda d: d.key):
        peers = seen.setdefault(doc.scope, [])
        twin = next(
            (
                p
                for p in peers
                if similarity(p.sig, doc.sig) >= threshold
            ),
            None,
        )
        if twin is None:
            peers.append(doc)
        else:
            found[doc.key] = twin
    return found
