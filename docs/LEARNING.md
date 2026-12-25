# Learning Log

## Chunk-overlap tradeoff

When I split long Wikipedia articles into fixed word windows, a fact or name can
sit right across a chunk boundary and get cut in half. Adding overlap (for
example, 30 overlapping words on a 150-word chunk) keeps surrounding context on
both sides of each cut so retrieval can still find boundary facts. The tradeoff
is higher cost: more chunks to embed, a larger index on disk, and more
near-duplicate hits crowding the top results.

## Why a topical corpus

Taking completely random articles across three languages makes it hard to write
focused, answerable questions and leaves too little overlap between languages.
Filtering for articles mentioning `भारत` (Hindi/Marathi) or `India` (English)
keeps the corpus centered on a shared topic so both same-language and
cross-lingual retrieval can actually be evaluated against known answer chunks.

## What `pip install -e .` does

Running `pip install -e .` installs `polyglyph` in editable mode from `src/`.
That means Python can import `polyglyph` from any script, test, or directory
without hacking `sys.path`, and edits to files under `src/polyglyph/` take
effect immediately without reinstalling.

## What CI does

The GitHub Actions workflow in `.github/workflows/ci.yml` installs the project
with `pip install -e . pytest ruff` on a clean Ubuntu Python 3.11 runner and runs
`ruff check .` and `pytest -q` on every push and pull request. It catches lint
errors, broken imports, and test regressions before bad changes land on `main`.
Because CI does not download models or call the network, unit tests stay fast
and use fakes instead of `sentence_transformers` or torch models.

## An eval set is tied to the exact corpus version it was built from

Every entry in `eval/questions.jsonl` stores `relevant_chunk_ids` such as
`hi-2383-2`, which depend on both which documents passed filtering and how those
documents were chunked. When I tested `--min-mentions 3` instead of
`--min-mentions 1`, the document set and chunk IDs shifted and broke 30 of the
81 evaluation questions. Changing corpus filters, chunk size, overlap, or
snapshot version invalidates the eval set unless the chunk IDs are remapped or
rebuilt alongside it.

- [ ] I reviewed and understand this
