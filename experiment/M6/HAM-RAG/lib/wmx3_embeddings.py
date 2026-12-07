"""Shared FYP embeddings with local lexical features for the WMX3 indexes."""

from collections import Counter
import hashlib
import math
import re

from config import COMPAT_API_KEY, COMPAT_BASE_URL, require_compat_credentials
from experiment.shared.userlib.embedding_api import DEFAULT_REMOTE_MODEL, build_embedding_client


INDEX_EMBEDDING = {
    "provider": "openai-compatible",
    "model": DEFAULT_REMOTE_MODEL,
    "dimension": 3072,
    "lexical_features": "normalized_hashed_term_frequency_v1",
}
TERMS = re.compile(r"\w+")


def lexical_features(text):
    counts = Counter(TERMS.findall(text.casefold()))
    weights = Counter()
    for term, count in counts.items():
        # Stable integer dimensions work across processes and remain within Milvus's index range.
        digest = hashlib.blake2s(term.encode("utf-8"), digest_size=4).digest()
        index = int.from_bytes(digest, "big") & 0x7FFFFFFF
        weights[index] += 1.0 + math.log(count)
    norm = math.sqrt(sum(weight**2 for weight in weights.values()))
    return {index: weight / norm for index, weight in weights.items()} if norm else {}


class WMX3TextEmbedder:
    dimension = INDEX_EMBEDDING["dimension"]

    def __init__(self):
        require_compat_credentials()
        self.requests = 0
        self.usage = Counter()
        self.client = build_embedding_client(
            api_key=COMPAT_API_KEY,
            base_url=COMPAT_BASE_URL,
            model=INDEX_EMBEDDING["model"],
            dimensions=self.dimension,
        )

    def get_vector(self, texts, return_sparse=False):
        batch = [texts] if isinstance(texts, str) else list(texts)
        result = self.client.encode_with_usage(batch)
        self.requests += 1
        self.usage.update(result.usage or {})
        dense = result.vectors
        if dense.shape != (len(batch), self.dimension):
            raise ValueError(f"Expected {self.dimension}-dimensional WMX3 embeddings, got {dense.shape}")
        if return_sparse:
            return {"dense_vecs": dense, "lexical_weights": [lexical_features(text) for text in batch]}
        return dense

    def close(self):
        self.client.close()
