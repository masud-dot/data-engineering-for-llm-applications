def load(
    root: Path,
    name: str,
    until: str | int | None = None,
    profile: str | None = None,
) -> list[Stage]:
    limit = chapter_no(until)
    folders = [root / name]
    if profile:
        folders.append(root / "profiles" / profile / name)
    merged: dict[str, dict[str, Any]] = {}
    for folder in folders:
        if not folder.is_dir():
            continue
        for base, path in _files(folder):
            data = _read(path)
            if int(data.get("chapter", 0)) > limit:
                continue
            _merge(merged.setdefault(base, {}), data)
    return [
        Stage(
            name=key,
            chapter=int(value["chapter"]),
            callable=str(value["callable"]),
            params=dict(value.get("params", {})),
        )
        for key, value in sorted(merged.items())
        if "callable" in value
    ]
