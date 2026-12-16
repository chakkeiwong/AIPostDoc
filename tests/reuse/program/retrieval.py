"""Run in the selected retriever's environment. Inputs contain no answer fields."""
import asyncio
import json
from pathlib import Path
import re
import sys


def lexical(texts):
    from rank_bm25 import BM25Okapi
    from sklearn.feature_extraction.text import TfidfVectorizer
    tokens = [re.findall(r"\w+", s.lower()) for s in texts]
    # Fit the vocabulary on the documents only.
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(texts[1:])
    return {"tfidf": (vectors @ vectorizer.transform(texts[:1]).T).toarray().ravel(),
            "bm25": BM25Okapi(tokens[1:]).get_scores(tokens[0])}


def dense_encoder(work, *, token_limit=None):
    import onnxruntime as ort
    from tokenizers import Tokenizer
    import numpy as np
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    session = ort.InferenceSession(str(work / "models/model.onnx"), options,
                                   providers=["CPUExecutionProvider"])
    tokenizer = Tokenizer.from_file(str(work / "models/tokenizer.json"))
    if token_limit is not None:
        tokenizer.enable_truncation(max_length=token_limit)
    tokenizer.enable_padding()

    def encode(texts):
        encoded = tokenizer.encode_batch(texts)
        feed = {k: np.asarray([getattr(e, field) for e in encoded], dtype=np.int64)
                for k, field in (("input_ids", "ids"), ("attention_mask", "attention_mask"),
                                 ("token_type_ids", "type_ids"))}
        hidden = session.run(None, feed)[0]
        mask = feed["attention_mask"][..., None]
        pooled = (hidden * mask).sum(axis=1) / mask.sum(axis=1)
        pooled /= np.linalg.norm(pooled, axis=1, keepdims=True)
        return pooled, [bool(e.overflowing) for e in encoded]
    return encode


def dense(work):
    encode = dense_encoder(work)

    def rank(texts):
        pooled, _ = encode(texts)
        return {"minilm": pooled[1:] @ pooled[0]}
    return rank


async def paperqa(texts):
    from paperqa.llms import NumpyVectorStore, SparseEmbeddingModel
    from paperqa.types import Doc, Text
    model = SparseEmbeddingModel()
    embeddings = await model.embed_documents(texts[1:])
    doc = Doc(docname="Record", dockey="record", citation="Development example")
    documents = [Text(doc=doc, name=str(i), text=texts[i], embedding=v)
                 for i, v in enumerate(embeddings, 1)]
    store = NumpyVectorStore()
    await store.add_texts_and_embeddings(documents)
    hits, scores = await store.similarity_search(texts[0], len(documents), model)
    result = [None] * len(documents)
    for hit, score in zip(hits, scores, strict=True):
        result[documents.index(hit)] = score
    return {"paperqa": result}


def main(mode, work, output):
    cases = json.loads((work / "inputs/records.json").read_text())
    import numpy as np
    rank = {"bank": lexical, "qa": lambda texts: asyncio.run(paperqa(texts))}.get(mode)
    if mode == "dense":
        rank = dense(work)
    runs = {}
    for reverse in (False, True):
        for c in cases:
            ids = [4, 3, 2, 1] if reverse else [1, 2, 3, 4]
            texts = [c["question"]] + [c["passages"][i-1] for i in ids]
            for label, scores in rank(texts).items():
                if not np.isfinite(scores).all() or len(scores) != len(ids):
                    raise ValueError("invalid search scores")
                order = sorted(range(4), key=lambda i: -scores[i])
                key = label + ("_reverse" if reverse else "")
                runs.setdefault(key, {})[c["id"]] = [ids[i] for i in order[:2]]
    output.write_text(json.dumps(runs, indent=2) + "\n")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
