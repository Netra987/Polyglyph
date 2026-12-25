from polyglyph.fusion import char_ngrams, rrf_fuse, tokenize


def test_tokenize_keeps_devanagari_words_whole():
    assert tokenize("भारत की राजधानी क्या है?") == ["भारत", "की", "राजधानी", "क्या", "है"]


def test_tokenize_strips_punctuation_and_lowercases():
    assert tokenize("Who was the first PM, of India?") == [
        "who", "was", "the", "first", "pm", "of", "india",
    ]


def test_char_ngrams_short_and_long_tokens():
    assert char_ngrams("ab") == ["ab"]
    assert char_ngrams("india", n=4) == ["indi", "ndia"]


def test_rrf_prefers_chunks_ranked_well_in_both_lists():
    first = [{"chunk_id": "a"}, {"chunk_id": "b"}]
    second = [{"chunk_id": "c"}, {"chunk_id": "a"}]
    fused = rrf_fuse([first, second], top_n=3)
    assert [h["chunk_id"] for h in fused] == ["a", "c", "b"]