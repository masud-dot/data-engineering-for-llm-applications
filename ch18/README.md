# Chapter 18: Data for AI Agents and MCP Tools

> A permission-checked semantic layer for agents, freshness-bounded tool contracts and an MCP server.

Code listings from Chapter 18 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 18.1 | [`listing-01.sql`](listing-01.sql) | SQL | The `agent` schema: claim facts, a semantic view and index freshness |
| 18.2 | [`listing-02.py`](listing-02.py) | Python | Syncing claim facts for the agent |
| 18.3 | [`listing-03.py`](listing-03.py) | Python | `ClaimStatus` contract with a freshness check |
| 18.4 | [`listing-04.py`](listing-04.py) | Python | MCP server exposing `claim_status` and `search_documents` tools |
| 18.5 | [`listing-05.json`](listing-05.json) | JSON | A `claim_status` tool result |
| 18.6 | [`listing-06.py`](listing-06.py) | Python | Agent tests: the view keeps the contract; region limits; stale data refused |

---

[← Chapter 17](../ch17/) · [Contents](../README.md#chapters) · [Chapter 19 →](../ch19/)
