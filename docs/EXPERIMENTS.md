# Experiments

## Chunk size and token lengths

Measured against the `intfloat/multilingual-e5-base` tokenizer (512-token limit):

| Chunk size (words) | Hindi median tokens | Marathi median tokens | English median tokens | Marathi over 512 tokens |
|---|---:|---:|---:|---:|
| 200 | 310 | 407 | 302 | 2.6% |
| 150 | 234 | 307 | 226 | 0.3% |

Marathi uses about 2 tokens per word (307 / 150 ≈ 2.05, 407 / 200 ≈ 2.04) compared
to about 1.5 tokens per word for English (226 / 150 ≈ 1.51, 302 / 200 ≈ 1.51)
because `intfloat/multilingual-e5-base`'s multilingual SentencePiece vocabulary
allocates fewer whole-word tokens to Devanagari and morphologically rich Marathi
inflections, splitting words into more subword pieces. Dropping from 200-word to
150-word chunks cut Marathi chunks exceeding the 512-token encoder window from
2.6% to 0.3%, avoiding silent truncation.

## Probe-query findings

Summary of the 12 probe queries recorded in [probe_results.md](probe_results.md)
(`data/index_w150_balanced`, `intfloat/multilingual-e5-base`):

- **Cross-language retrieval works:** English queries can surface relevant Hindi
  and Marathi chunks (for example, "Who wrote the Indian constitution?" ranks
  Marathi `भारताचे संविधान` #1 and `बाबासाहेब आंबेडकर` #2–#3, and "Where does the
  Ganges river originate?" ranks Hindi `गंगा नदी` #2), and the Hindi prime minister
  query retrieves Marathi `अटलबिहारी वाजपेयी` at #2.
- **Dense search matches topic, not the answer:** "भारत की राजधानी क्या है?"
  returns `हैदराबाद` (#1) and `रायलसीमा` (#3) rather than Delhi; "Who was the
  first Prime Minister of India?" returns `Bal Thackeray` and `Benjamin Disraeli`;
  "How tall is Mount Everest?" returns a chunk comparing another peak's height to
  Everest instead of stating Everest's height.
- **Date-list pages act as noise:** Almanac/date articles (`जुलै २५`,
  `फेब्रुवारी २६`, `जानेवारी ११`, `August 13`, `April 26`, `August 21`) repeatedly
  show up in top-5 hits for unrelated factual questions.
- **Same-language bias:** Queries strongly favor chunks in the same script/language
  even when irrelevant — English queries return mostly English pages (such as
  `ATM` and `Algorithm` for quantum computing), and the Marathi prime minister
  query returns 5/5 Marathi chunks.
- **Compressed scores:** Top-5 cosine similarities sit tightly between about
  `0.77` and `0.88` regardless of relevance (off-topic hits like
  "Applications of quantum computing" → `ATM` score `0.801`, and "What is the
  capital of France?" → `August 13` score `0.787`), so raw dense scores do not
  reliably separate good matches from bad ones.

## Evaluation set construction

`eval/questions.jsonl` (81 questions across Hindi, Marathi, and English,
including cross-lingual pairs) was drafted with an LLM from random chunks sampled
into `eval/annotation_sheet.md` via `scripts/make_annotation_sheet.py` and
converted with `scripts/build_eval.py`.

- **Human review status:** TODO — fill in `N reviewed, M edited`.
