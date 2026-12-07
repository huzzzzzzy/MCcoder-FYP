"""Reuse the shared document index behind graph_search, with measured usage."""
from experiment.shared.userlib.vector_search_bridge import VectorDatabaseSearcher


class _MeteredEmbedding:
    def __init__(self, client):
        self.client = client
        self.calls = 0
        self.usage = {}
        self.missing_usage = 0

    def embed_query(self, query):
        self.calls += 1
        response = self.client.encode_with_usage([query])
        if isinstance(response.usage, dict):
            for key, value in response.usage.items():
                if type(value) is int and value >= 0:
                    self.usage[key] = self.usage.get(key, 0) + value
        else:
            self.missing_usage += 1
        return response.vectors[0].tolist()

    def close(self):
        self.client.close()


class GraphDocumentSearcher(VectorDatabaseSearcher):
    """The host bridge owns this lazy searcher and closes its existing clients."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._meter = _MeteredEmbedding(self._embedding_backend)
        self._embedding_backend = self._meter

    def search(self, query, *, collection="all", top_k=5):
        calls = self._meter.calls
        usage = dict(self._meter.usage)
        missing = self._meter.missing_usage
        result = super().search(query, collection=collection, top_k=top_k)
        result.update(
            embedding_api_calls=self._meter.calls - calls,
            embedding_usage={k: value - usage.get(k, 0) for k, value in self._meter.usage.items()},
            embedding_usage_status="reported" if self._meter.missing_usage == missing else "missing",
            embedding_api_calls_complete=True,
        )
        return result

    def close(self):
        try:
            super().close()
        finally:
            self._meter.close()
