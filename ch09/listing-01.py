class Embedder(Protocol):
    name: str  # the model
    revision: str  # anything else that changes its vectors
    languages: frozenset[str]  # trained on; empty: any

    def embed(self, texts: list[str]) -> list[Vector]: ...


def model_id(embedder: Embedder) -> str:
    """Stored with every vector; equal IDs mean comparable."""
    return f"{embedder.name}@{embedder.revision}"


def get(name: str) -> Embedder:
    if name == "local":
        from llmdata.embed.local import LocalEmbedder

        return LocalEmbedder()
    return FakeEmbedder()


def choose(ctx: Context) -> str:
    """Run configuration, then environment, then stage file."""
    return str(
        ctx.conf.get("embedder")
        or os.environ.get("EMBEDDER")
        or ctx.params.get("embedder", "fake")
    )
