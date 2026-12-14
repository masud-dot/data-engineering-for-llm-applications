def embed_partition(
    name: str, rows: Iterable[Row]
) -> Iterator[Out]:
    """On a worker: load the model once, embed in batches."""
    embedder, part = get(name), list(rows)
    for start in range(0, len(part), 64):
        some = part[start : start + 64]
        vectors = embedder.embed([text for _, _, text in some])
        for (key, ordinal, _), vec in zip(
            some, vectors, strict=True
        ):
            yield key, ordinal, [float(x) for x in vec]


def on_spark(
    rows: list[Row], name: str, master: str, n: int
) -> list[Out]:
    """The distributed part: rows in, vectors out."""
    # only in the spark profile
    from pyspark.sql import SparkSession

    os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
    spark = SparkSession.builder.master(master).getOrCreate()
    try:
        job = spark.sparkContext.parallelize(rows, n)
        done = job.mapPartitions(partial(embed_partition, name))
        out: list[Out] = done.collect()
        return out
    finally:
        spark.stop()
