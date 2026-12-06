# Retrieval Judgment Queue

Build a human review queue for comparing search systems. Pool top-ranked documents across runs, remove already assessed query-document pairs and keep the contributing ranks for inspection.

## Quick start

Clone or download this repository and open its root with Python 3.9 or newer. No extra packages are required.

    python pool.py examples/runs.csv examples/judged.csv --depth 2
    python -m unittest discover -s tests -v

The refund query produces two review items. Document d2 appears once with keyword rank 2 and semantic rank 1. Document d3 follows with semantic rank 2. The assessed d1 and third-ranked d4 are excluded.

## Data and ordering

Use UTF-8 CSV with the exact sample headers. Supply one positive integer rank per run, query and document. Gaps in rank are allowed. Both document and rank must be unique within each run and query. Identifiers are case-sensitive. The judgments file lists completed pairs regardless of relevance grade. Start with just its header for a new collection.

Within each query, the queue prioritizes the best rank, then the most contributing runs, then document ID. JSON contains IDs and rank provenance. To prepare a blinded assessment, hide ranks from the assessor. Add completed pairs to the judgments export and rerun. Pooling only samples the supplied runs and depth. See the [FAQ](faq.md) for interpretation and limits.
