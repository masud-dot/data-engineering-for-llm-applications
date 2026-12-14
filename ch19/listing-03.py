def monthly(
    f: Facts, p: dict[str, Any], k: int
) -> dict[str, float]:
    """Pounds a month at production volume, from
    one index's facts."""
    u = p["usage"]
    rate = {
        n: v / 1e6 for n, v in p["per_million_tokens"].items()
    }
    # a projection, not a run
    scale = u["documents"] / f.documents
    tokens = f.chars / p["chars_per_token"] * scale
    prompts = (
        u["queries"] * k * f.chars / f.chunks
        / p["chars_per_token"]
    )
    answers = u["queries"] * u["answer_tokens"]
    return {
        "embedding": (
            tokens * u["changed_share"] * rate["embedding"]
        ),
        "storage": (
            f.bytes * scale / 1e9 * p["storage_gb_month"]
        ),
        "prompts": prompts * rate["prompt"],
        "answers": answers * rate["answer"],
    }


def reembed(f: Facts, p: dict[str, Any]) -> float:
    """Pounds to embed the whole index once, at
    production volume."""
    scale = int(p["usage"]["documents"]) / f.documents
    tokens = f.chars / float(p["chars_per_token"]) * scale
    return (
        tokens * float(
            p["per_million_tokens"]["embedding"]
        ) / 1e6
    )
