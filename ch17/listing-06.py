def publish(ctx: Context) -> None:
    """Write the files and their manifest once;
    never rewrite them."""
    name = str(ctx.params["name"])
    with connect(ctx.settings.dsn) as conn:
        version = latest(conn, name)
        out = (
            ctx.settings.data_dir
            / f"datasets/{name}/v{version}"
        )
        if out.exists():
            return
        tmp = out.with_name(f"{out.name}.tmp")
        tmp.mkdir(parents=True, exist_ok=True)
        manifest: dict[str, Any] = {
            "name": name, "version": version
        }
        manifest |= {"files": {}, "documents": []}
        for split in ("train", "validation"):
            found = conn.execute(KEPT, (name, version, split))
            rows = found.fetchall()
            text = "".join(chat(p, c) for p, c, _ in rows)
            (tmp / f"{split}.jsonl").write_text(text)
            digest = hashlib.sha256(text.encode()).hexdigest()
            entry = {"examples": len(rows), "sha256": digest}
            manifest["files"][f"{split}.jsonl"] = entry
            manifest["documents"] += [doc for _, _, doc in rows]
        reasons = conn.execute(
            REJECTED, (name, version)
        ).fetchall()
        manifest["rejected"] = dict(reasons)
        text = json.dumps(manifest, indent=1)
        (tmp / "manifest.json").write_text(text)
    # the version appears whole or not at all
    os.replace(tmp, out)
    files = manifest["files"]
    done = [f"{e['examples']} in {f}" for f, e in files.items()]
    print(f"{name} v{version}: {', '.join(done)}")
