SOURCE = (
    "SELECT d.doc_key, d.version, c.region, c.text"
    " FROM search_chunks c JOIN documents d USING (doc_key)"
    " WHERE d.origin = 'wordings' AND c.section = '1. Cover'"
    " ORDER BY c.chunk_id"
)


def candidates(conn: Conn) -> list[dict[str, str]]:
    """One question per schedule row of each wording."""
    found = []
    for key, version, region, text in conn.execute(SOURCE):
        for row in ROW.finditer(text):
            found.append(
                {
                    "question": QUESTION.format(
                        **row.groupdict()
                    ),
                    "region": region,
                    "role": "underwriter",
                    "evidence": row.group(0),
                    "doc_key": key,
                    "doc_version": version,
                }
            )
    return found
