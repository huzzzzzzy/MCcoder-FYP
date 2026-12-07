"""Read-only functional knowledge tools with reusable document vectors.

Keyword search, graph traversal and source reads use only the Python standard
library. Semantic search embeds the query only; corpus vectors are immutable.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import re
import sqlite3

SCHEMA = 'wmx3_function_knowledge_v1'
KINDS = {'all', 'topic', 'api', 'type', 'guide', 'sample', 'document'}
QUERY_ALIASES = {'运动': 'motion', '定位': 'position StartPos', '速度': 'velocity profile',
                 '曲线': 'profile', '梯形': 'trapezoidal', '插补': 'interpolation',
                 '直线': 'linear', '圆弧': 'circular', '触发': 'trigger', '事件': 'event',
                 '输入': 'input', '输出': 'output', '日志': 'logging', '回零': 'homing',
                 '同步': 'synchronization', '凸轮': 'ECAM', '缓冲': 'buffer',
                 '补偿': 'compensation', '转矩': 'torque', '仿真': 'simulation'}


class KnowledgeError(ValueError):
    pass


def digest_file(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def confined(root, relative):
    p = Path(relative)
    if p.is_absolute() or '..' in p.parts:
        raise KnowledgeError('Invalid contained path')
    target = Path(root) / p
    if target.is_symlink() or not target.resolve().is_relative_to(Path(root).resolve()):
        raise KnowledgeError('Path escapes the knowledge package')
    return target


def bounded_integer(value, name, low, high):
    if type(value) is not int or not low <= value <= high:
        raise KnowledgeError(f'{name} must be an integer in {low}..{high}')
    return value


def normalize_id(value):
    if not isinstance(value, str) or not value or len(value) > 512:
        raise KnowledgeError('node_id must be a nonempty node identifier')
    return value[3:] if value.startswith('kb:') else value


def external_id(value):
    return 'kb:' + value


def terms(query):
    expanded = query + ' ' + ' '.join(v for k, v in QUERY_ALIASES.items() if k in query)
    words = re.findall(r'[A-Za-z_][A-Za-z_0-9]*|[\u4e00-\u9fff]+', expanded)
    parts = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', expanded)
    words.extend(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', parts))
    return list(dict.fromkeys(w.lower() for w in words if len(w) > 1))[:32]


class KnowledgeBase:
    def __init__(self, directory=None, *, embedding_backend=None):
        self.directory = Path(directory or Path(__file__).parent).resolve()
        self.manifest = json.loads((self.directory / 'manifest.json').read_text())
        if self.manifest.get('schema') != SCHEMA:
            raise KnowledgeError('Unsupported knowledge package schema')
        self.snapshot_sha = self.manifest['snapshot_sha256']
        self.revision = confined(self.directory, self.manifest['revision'])
        self.database = self.revision / 'graph.sqlite3'
        if digest_file(self.database) != self.manifest['files']['graph.sqlite3']:
            raise KnowledgeError('Knowledge database hash mismatch')
        self.embedding_backend = embedding_backend
        self._vectors = self._rows = self._norms = None
        self._source_cache = {}
        self._query_cache = {}

    def _connect(self):
        c = sqlite3.connect(self.database.as_uri() + '?mode=ro&immutable=1', uri=True)
        c.row_factory = sqlite3.Row
        return c

    def _node(self, identity):
        key = normalize_id(identity)
        with self._connect() as c:
            row = c.execute('SELECT * FROM nodes WHERE id=?', (key,)).fetchone()
        if row is None:
            raise KnowledgeError('Unknown knowledge node: ' + key)
        return dict(row)

    def has_node(self, identity):
        try:
            self._node(identity)
            return True
        except KnowledgeError:
            return False

    def _summary(self, node):
        meta = json.loads(node['metadata'])
        kind = {'root': 'topic', 'topic': 'topic', 'guide': 'document', 'sample': 'sample',
                'api': 'api', 'type': 'type'}[node['kind']]
        source = node['legacy_source'] or ''
        result = dict(id=external_id(node['id']), kind=kind, resource_kind=node['kind'],
                      title=node['title'], source=source, source_sha256=node['origin_sha256'],
                      content_sha256=node['content_sha256'],
                      excerpt={'text': node['body'][:650], 'truncated': len(node['body']) > 650},
                      function_id=external_id(node['parent_id']) if node['parent_id'] else None,
                      knowledge_snapshot_sha256=self.snapshot_sha,
                      document_locations=[{'read_path': source, 'offset': node['source_line_base'], 'limit': 1}] if source else [])
        if meta.get('organization'):
            result['functional_placement'] = meta['organization']
        return result

    def functions_for_source(self, source):
        # API/guide sources identify one page. Sample collections need a line
        # range and are intentionally not expanded into every function here.
        if not isinstance(source, str) or not source.startswith('wmx3_kb/grep_docs/'):
            return []
        with self._connect() as c:
            rows = c.execute('SELECT DISTINCT parent_id FROM nodes WHERE legacy_source=?', (source,)).fetchall()
        return [self._summary(self._node(row[0])) for row in rows]

    def _topic(self, value):
        if value is None:
            return None
        key = normalize_id(value)
        if not key.startswith('topic:'):
            key = 'topic:' + key
        if self._node(key)['kind'] != 'topic':
            raise KnowledgeError('function must identify a function node')
        return key

    def _matches(self, node, kind, function):
        if kind != 'all' and not (node['kind'] == kind or kind == 'sample' and node['kind'] == 'sample'
                                  or kind == 'document' and node['kind'] in {'api', 'type', 'guide'}):
            return False
        if function is not None:
            with self._connect() as c:
                if node['id'] != function and not c.execute(
                        'SELECT 1 FROM memberships WHERE topic=? AND node_id=?', (function, node['id'])).fetchone():
                    return False
        return True

    def _keyword(self, query, kind, function, limit):
        words = terms(query)
        if not words:
            return []
        match = ' OR '.join('"' + w.replace('"', '""') + '"' for w in words)
        params = [match]
        where = []
        if kind != 'all':
            allowed = ['api', 'type', 'guide'] if kind == 'document' else [kind]
            where.append('n.kind IN (' + ','.join('?' for _ in allowed) + ')')
            params.extend(allowed)
        if function:
            where.append('(n.id=? OR n.id IN (SELECT node_id FROM memberships WHERE topic=?))')
            params.extend([function, function])
        sql = ('SELECT n.*,bm25(search,0,8,1) AS lexical_rank FROM search '
               'JOIN nodes n ON n.id=search.node_id WHERE search MATCH ?' +
               (' AND ' + ' AND '.join(where) if where else '') + ' ORDER BY lexical_rank LIMIT 300')
        with self._connect() as c:
            rows = [dict(row) for row in c.execute(sql, params)]
        q = query.strip().lower()
        rows.sort(key=lambda n: (0 if n['title'].lower() == q or n['title'].lower().endswith('::' + q) else
                                 1 if q in n['title'].lower() else 2, n['lexical_rank'], n['id']))
        return rows[:limit]

    def _load_vectors(self):
        if self._vectors is not None:
            return
        import numpy as np
        info = self.manifest['vectors']
        matrix = confined(self.directory, info['matrix'])
        rows = confined(self.directory, info['rows'])
        if digest_file(matrix) != info['matrix_sha256'] or digest_file(rows) != info['rows_sha256']:
            raise KnowledgeError('Vector snapshot hash mismatch')
        self._vectors = np.load(matrix, mmap_mode='r', allow_pickle=False)
        self._rows = json.loads(rows.read_text())
        if self._vectors.shape != (info['count'], info['dimension']) or len(self._rows) != info['count']:
            raise KnowledgeError('Vector snapshot shape mismatch')
        self._norms = np.linalg.norm(self._vectors, axis=1)
        if not np.isfinite(self._vectors).all() or (self._norms <= 0).any():
            raise KnowledgeError('Invalid corpus vectors')

    def _embed_query(self, query):
        if self.embedding_backend is not None:
            backend = self.embedding_backend
            if hasattr(backend, 'encode_with_usage'):
                response = backend.encode_with_usage([query])
                return response.vectors[0], response.usage
            return backend.embed_query(query), None
        # Reuse the project's existing client and configuration when available.
        workspace = self.directory.parent.parent
        import sys
        if (workspace / 'experiment/shared/userlib/embedding_api.py').is_file():
            if str(workspace) not in sys.path:
                sys.path.insert(0, str(workspace))
            from experiment.shared.userlib.embedding_api import build_embedding_client
            self.embedding_backend = build_embedding_client()
            return self._embed_query(query)
        import os
        from urllib.request import Request, urlopen
        key = os.environ.get('COMPAT_API_KEY')
        if not key:
            raise KnowledgeError('Set COMPAT_API_KEY, or provide an embedding_backend, for semantic queries')
        endpoint = self.manifest['vectors']['query_endpoint']
        if os.environ.get('COMPAT_BASE_URL'):
            base = os.environ['COMPAT_BASE_URL'].rstrip('/')
            endpoint = base if base.endswith('/embeddings') else base + '/embeddings'
        request = Request(endpoint, data=json.dumps({'model': self.manifest['vectors']['model'],
                          'input': [query]}).encode(), headers={'Content-Type': 'application/json',
                          'Authorization': 'Bearer ' + key})
        with urlopen(request, timeout=60) as response:
            data = json.load(response)
        records = data.get('data')
        if not isinstance(records, list) or len(records) != 1 or records[0].get('index') != 0:
            raise KnowledgeError('Invalid query embedding response')
        return records[0]['embedding'], data.get('usage')

    def search_vector(self, vector, *, kind='all', function=None, limit=5):
        """Search reused corpus vectors with a supplied query vector; no remote call."""
        import numpy as np
        if kind not in KINDS:
            raise KnowledgeError('Unsupported kind')
        limit = bounded_integer(limit, 'limit', 1, 8)
        function = self._topic(function)
        self._load_vectors()
        q = np.asarray(vector, dtype=np.float32)
        if q.shape != (self.manifest['vectors']['dimension'],) or not np.isfinite(q).all() or not np.linalg.norm(q):
            raise KnowledgeError('Invalid query embedding')
        q = q / np.linalg.norm(q)
        # Compute cosine similarity without modifying the reused corpus vectors.
        similarities = (self._vectors @ q) / self._norms
        hits, seen = [], set()
        for index in np.argsort(-similarities, kind='stable'):
            record = self._rows[int(index)]
            targets = record['node_ids']
            if kind == 'topic':
                targets = list(dict.fromkeys(self._node(t)['parent_id'] if self._node(t)['kind'] != 'topic' else t
                                             for t in targets))
            for target in targets:
                if not target or target in seen:
                    continue
                n = self._node(target)
                if not self._matches(n, kind, function):
                    continue
                seen.add(target)
                value = self._summary(n)
                value.update(retrieval='semantic', similarity=float(similarities[index]),
                             vector_id=record['id'], vector_collection=record['collection'])
                hits.append(value)
                if len(hits) >= limit:
                    return hits
        return hits

    def search(self, query, *, kind='all', mode='keyword', function=None, limit=5):
        if not isinstance(query, str) or not query.strip() or len(query) > 2000:
            raise KnowledgeError('query must contain 1..2000 characters')
        if kind not in KINDS or mode not in {'keyword', 'semantic', 'hybrid'}:
            raise KnowledgeError('Unsupported search kind or mode')
        limit = bounded_integer(limit, 'limit', 1, 8)
        function_id = self._topic(function)
        hits, warnings, usage, calls = [], [], None, 0
        if mode != 'keyword':
            try:
                cache_key = (query, kind, function_id, limit)
                if cache_key in self._query_cache:
                    hits = json.loads(json.dumps(self._query_cache[cache_key]))
                else:
                    calls = 1
                    vector, usage = self._embed_query(query)
                    hits = self.search_vector(vector, kind=kind, function=function_id, limit=limit)
                    self._query_cache[cache_key] = hits
            except Exception:
                if mode == 'semantic':
                    raise KnowledgeError('Semantic query failed; retry mode=keyword') from None
                warnings.append('Semantic query unavailable; used keyword retrieval.')
        if mode != 'semantic':
            lexical = self._keyword(query, kind, function_id, limit)
            lexical_hits = [{**self._summary(n), 'retrieval': 'keyword'} for n in lexical]
            # Keep exact symbol matches ahead of broad semantic neighbors.
            exact = [h for h in lexical_hits if h['title'].lower() == query.lower() or
                     h['title'].lower().endswith('::' + query.lower())]
            merged = {h['id']: h for h in [*exact, *hits, *lexical_hits]}
            order = list(dict.fromkeys(h['id'] for h in [*exact, *hits, *lexical_hits]))
            hits = [merged[k] for k in order[:limit]]
        return dict(query=query, kind=kind, mode=mode, function=function_id, hits=hits[:limit],
                    knowledge_snapshot_sha256=self.snapshot_sha, embedding_api_calls=calls,
                    vector_query_count=int(mode != 'keyword' and not warnings and calls > 0),
                    document_vector_query_count=int(mode != 'keyword' and not warnings and calls > 0),
                    embedding_usage=usage, embedding_usage_status='reported' if isinstance(usage, dict) else
                    'not_called' if not calls else 'missing', embedding_api_calls_complete=not warnings,
                    search_warnings=warnings)

    def expand(self, node_id, *, relation=None, limit=20, offset=0, direction='both'):
        n = self._node(node_id)
        limit = bounded_integer(limit, 'limit', 1, 40)
        offset = bounded_integer(offset, 'offset', 0, 1000000)
        if direction not in {'both', 'out', 'in'}:
            raise KnowledgeError('direction must be both, out, or in')
        if relation is not None and (not isinstance(relation, str) or len(relation) > 80):
            raise KnowledgeError('Invalid relation')
        where = '(src=? OR dst=?)' if direction == 'both' else 'src=?' if direction == 'out' else 'dst=?'
        params = [n['id'], n['id']] if direction == 'both' else [n['id']]
        if relation:
            where += ' AND relation=?'
            params.append(relation)
        with self._connect() as c:
            found = c.execute('SELECT * FROM edges WHERE ' + where +
                              ' ORDER BY relation,src,dst LIMIT ? OFFSET ?', [*params, limit + 1, offset]).fetchall()
        records, neighbors = [], {}
        for edge in found[:limit]:
            other = edge['dst'] if edge['src'] == n['id'] else edge['src']
            neighbors[other] = self._summary(self._node(other))
            records.append(dict(src=external_id(edge['src']), dst=external_id(edge['dst']),
                                relation=edge['relation'], evidence=json.loads(edge['evidence'])))
        return dict(node=self._summary(n), neighbors=list(neighbors.values()), edges=records,
                    offset=offset,
                    truncated=len(found) > limit, has_more=len(found) > limit,
                    next_offset=offset + len(records) if len(found) > limit else None,
                    knowledge_snapshot_sha256=self.snapshot_sha)

    def read(self, node_id, *, offset=1, limit=120):
        n = self._node(node_id)
        offset = bounded_integer(offset, 'offset', 1, 1000000)
        limit = bounded_integer(limit, 'limit', 1, 2000)
        source = n['source_path']
        if source:
            path = confined(self.revision, source)
            if digest_file(path) != n['content_sha256']:
                raise KnowledgeError('Source content changed after publication')
            if n['legacy_source'] and digest_file(confined(self.revision, 'sources/' + n['legacy_source'])) != n['origin_sha256']:
                raise KnowledgeError('Original source container changed after publication')
            body = path.read_text()
        else:
            body = n['body']
        lines, output, size = body.splitlines(), [], 0
        for index in range(offset - 1, min(len(lines), offset - 1 + limit)):
            raw = lines[index].encode()
            text = raw[:2000].decode('utf-8', errors='ignore')
            if output and size + len(text.encode()) > 48 * 1024:
                break
            output.append(dict(number=index + 1, text=text, truncated=len(raw) > 2000))
            size += len(text.encode())
        next_offset = offset + len(output)
        locations = [dict(read_path=n['legacy_source'], offset=n['source_line_base'] + offset - 1,
                          limit=len(output))] if output and n['legacy_source'] else []
        return dict(node=self._summary(n), lines=output, offset=offset, total_lines=len(lines),
                    has_more=next_offset <= len(lines), next_offset=next_offset if next_offset <= len(lines) else None,
                    source_read_path=n['legacy_source'], source_line_offset=n['source_line_base'],
                    document_locations=locations, knowledge_snapshot_sha256=self.snapshot_sha)

    def call(self, tool, arguments):
        if not isinstance(arguments, dict):
            raise KnowledgeError('Tool arguments must be an object')
        methods = {'graph_search': self.search, 'graph_expand': self.expand, 'graph_read': self.read}
        if tool not in methods:
            raise KnowledgeError('Unsupported tool')
        result = methods[tool](**arguments)
        return dict(status='ok', schema_version=1, tool=tool, **result)

    def close(self):
        close = getattr(self.embedding_backend, 'close', None)
        if callable(close):
            close()

    def validate(self, *, vectors=True):
        with self._connect() as c:
            status = c.execute('PRAGMA integrity_check').fetchone()[0]
            nodes = [dict(n) for n in c.execute('SELECT * FROM nodes')]
            bad = c.execute('PRAGMA foreign_key_check').fetchall()
        if status != 'ok' or bad:
            raise KnowledgeError('Database integrity check failed')
        for n in nodes:
            if n['source_path'] and digest_file(confined(self.revision, n['source_path'])) != n['content_sha256']:
                raise KnowledgeError('Source hash mismatch: ' + n['id'])
            if n['legacy_source'] and digest_file(confined(self.revision, 'sources/' + n['legacy_source'])) != n['origin_sha256']:
                raise KnowledgeError('Original source hash mismatch: ' + n['id'])
        if vectors:
            self._load_vectors()
        return dict(status='ok', snapshot_sha256=self.snapshot_sha,
                    **self.manifest['counts'],
                    vectors=self.manifest['vectors']['count'] if vectors else 'not_checked')
