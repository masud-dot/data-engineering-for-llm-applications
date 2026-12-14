K = 5  # words per shingle
SIZE = 64  # hash functions in a signature
SEEDS = np.random.default_rng(2027).integers(
    1, 2**63, size=SIZE, dtype=np.uint64
) | np.uint64(1)


def shingles(text: str) -> np.ndarray:
    """Every run of K words, hashed to a 64-bit integer."""
    words = text.lower().split()
    grams = {
        " ".join(words[i : i + K])
        for i in range(max(1, len(words) - K + 1))
    }
    return np.array(
        [
            int.from_bytes(
                hashlib.blake2b(
                    g.encode(), digest_size=8
                ).digest()
            )
            for g in grams
        ],
        dtype=np.uint64,
    )


def signature(text: str) -> list[int]:
    """For each hash function, the smallest hash
    of any shingle."""
    hashes = (SEEDS[:, None] * shingles(text)) >> np.uint64(32)
    return [int(v) for v in hashes.min(axis=1)]


def similarity(a: list[int], b: list[int]) -> float:
    """The share of positions that agree: an estimate
    of Jaccard."""
    return sum(x == y for x, y in zip(a, b, strict=True)) / SIZE
