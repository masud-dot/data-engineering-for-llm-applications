def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_manifest(data_dir: Path) -> Manifest:
    """doc_key -> (hash, ref, origin, meta) for
    every landed file."""
    landing = data_dir / "landing"
    found: Manifest = {}
    for path in sorted(landing.rglob("*")):
        if not path.is_file() or path.name.startswith("."):
            continue  # hidden names are still being written
        rel = path.relative_to(landing)
        origin, region = rel.parts[0], rel.parts[1]
        meta = {"region": region, "roles": ROLES[origin]}
        found[f"file:{rel.as_posix()}"] = (
            sha256(path.read_bytes()),
            rel.as_posix(),
            origin,
            meta,
        )
    return found
