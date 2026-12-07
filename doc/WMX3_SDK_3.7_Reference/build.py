"""Publish source-bound functional graph snapshots, reusing existing vectors."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile

from knowledge_base import SCHEMA, KnowledgeBase, digest_file, json_text

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parent.parent
VECTOR_SOURCE = WORKSPACE / 'experiment/shared/vector_database/wmx3_knowledge_sdk37_r2'
DOC_ROOT = WORKSPACE / 'docs/wmx3_sdk37_compat'


def save_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def export_vectors():
    """Read Chroma on a disposable clone; never mutate the shared experiment DB."""
    from chromadb.config import Settings
    import chromadb
    import numpy as np
    os.environ['ANONYMIZED_TELEMETRY'] = 'False'
    export = HERE / '_vector_export'
    export.mkdir(exist_ok=True)
    origin = json.loads((VECTOR_SOURCE / 'build_manifest.json').read_text())
    with tempfile.TemporaryDirectory(prefix='wmx3-vector-copy-') as temp:
        clone = Path(temp) / 'index'
        shutil.copytree(VECTOR_SOURCE, clone)
        client = chromadb.PersistentClient(path=str(clone), settings=Settings(anonymized_telemetry=False))
        try:
            rows, vectors = [], []
            for key, info in sorted(origin['collections'].items()):
                response = client.get_collection(info['name']).get(include=['embeddings', 'metadatas', 'documents'])
                assert len(response['ids']) == info['record_count']
                for i in sorted(range(len(response['ids'])), key=lambda i: response['ids'][i]):
                    rows.append(dict(id=response['ids'][i], collection=key, metadata=response['metadatas'][i],
                                     document=response['documents'][i]))
                    vectors.append(response['embeddings'][i])
            matrix = np.asarray(vectors, dtype=np.float32)
            assert matrix.shape == (2074, 3072) and np.isfinite(matrix).all()
            np.save(export / 'embeddings.npy', matrix, allow_pickle=False)
            save_json(export / 'rows.json', rows)
            save_json(export / 'origin_manifest.json', origin)
        finally:
            client._system.stop()
    return export


def sample_origin(entry, body, original):
    start, end = entry['source_char_start'], entry['source_char_end']
    normalized = body.strip('\n')
    pos = original.find(normalized, max(0, start - 250), min(len(original), end + 250))
    if pos < 0:
        raise ValueError('Sample body no longer matches its original source: ' + str(entry['id']))
    base = original.count('\n', 0, pos) + 1 - (len(body) - len(body.lstrip('\n')))
    return max(1, base)


def build(*, refresh_graph=False, refresh_vectors=False):
    from bs4 import BeautifulSoup
    if refresh_graph:
        subprocess.run([sys.executable, str(WORKSPACE / 'tools/documentation/render_wmx3_graph.py')],
                       cwd=WORKSPACE, check=True)
    soup = BeautifulSoup((HERE / 'index.html').read_text(), 'html.parser')
    payload = json.loads(soup.select_one('#data').string)
    pages, edges = payload['pages'], payload['edges']
    assert len(pages) == 2087 and len(edges) >= 4000
    example_manifest = json.loads((WORKSPACE / 'docs/wmx3_cpp_examples/manifest.json').read_text())
    entries = {str(e['id']): e for e in example_manifest['entries'] + example_manifest['guide_examples']}
    exported = HERE / '_vector_export'
    published = json.loads((HERE / 'manifest.json').read_text()) if (HERE / 'manifest.json').is_file() else None
    reuse_published = not refresh_vectors and published is not None
    if reuse_published:
        if published['vectors']['source_manifest_sha256'] != digest_file(VECTOR_SOURCE / 'build_manifest.json'):
            raise ValueError('Shared vector manifest changed; rebuild with --refresh-vectors')
        matrix_input = HERE / published['vectors']['matrix']
        raw_rows = json.loads((HERE / published['vectors']['rows']).read_text())
        origin_manifest = json.loads((VECTOR_SOURCE / 'build_manifest.json').read_text())
    elif refresh_vectors or not (exported / 'embeddings.npy').is_file():
        exported = export_vectors()
    if not reuse_published:
        matrix_input = exported / 'embeddings.npy'
        raw_rows = json.loads((exported / 'rows.json').read_text())
        origin_manifest = json.loads((exported / 'origin_manifest.json').read_text())
    if origin_manifest != json.loads((VECTOR_SOURCE / 'build_manifest.json').read_text()):
        raise ValueError('Shared vector manifest changed; rebuild with --refresh-vectors')
    vector_dir = HERE / 'vectors'
    vector_dir.mkdir(exist_ok=True)
    matrix_sha = digest_file(matrix_input)
    matrix_file = vector_dir / (matrix_sha + '.npy')
    if not matrix_file.exists():
        shutil.copy2(matrix_input, matrix_file)

    source_map, source_hashes, origin_text = {}, {}, {}
    nodes = []
    sample_path = 'SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt'
    for key, p in pages.items():
        role = p.get('ref_role')
        kind = 'sample' if role == 'example' else role if role else 'topic' if p['kind'] == 'topic' else 'root'
        source = p.get('path', '')
        internal = ''
        legacy, base, origin_hash = '', 1, ''
        if source:
            source_file = WORKSPACE / source
            body = source_file.read_text()
            assert body == p['text'], 'Rendered data is stale: ' + source
            if p['kind'] == 'document':
                legacy = source_file.relative_to(DOC_ROOT).as_posix()
                internal = 'sources/' + legacy
                original_file = source_file
            else:
                entry = entries[key.removeprefix('example:')]
                internal = 'sources/examples/' + source_file.relative_to(WORKSPACE / 'docs/wmx3_cpp_examples').as_posix()
                original_file = (WORKSPACE / entry['source']) if entry.get('source_kind') == 'guide_code_block' else DOC_ROOT / sample_path
                legacy = original_file.relative_to(DOC_ROOT).as_posix()
                original = origin_text.setdefault(legacy, original_file.read_text())
                base = sample_origin(entry, body, original)
            origin_hash = digest_file(original_file)
            origin_text.setdefault(legacy, original_file.read_text())
            source_map[internal] = source_file
            source_hashes[internal] = digest_file(source_file)
            # Parent sources are retained for line/provenance validation.
            parent_internal = 'sources/' + legacy
            source_map[parent_internal] = original_file
            source_hashes[parent_internal] = origin_hash
        else:
            body = p['title'] + '\n' + key + '\n' + p.get('description', '') + '\n' + json_text(p.get('counts', {}))
        meta = {k: v for k, v in p.items() if k not in {'text', 'html'}}
        nodes.append(dict(id=key, kind=kind, title=p['title'], body=body,
                          source_path=internal, legacy_source=legacy, origin_sha256=origin_hash,
                          content_sha256=source_hashes[internal] if internal else sha256(body.encode()).hexdigest(), source_line_base=base,
                          parent_id=p.get('parent_id'), metadata=json_text(meta)))

    node_lookup = {n['id']: n for n in nodes}
    docs_by_source = {n['legacy_source']: n['id'] for n in nodes if n['kind'] in {'api', 'type', 'guide'}}
    mapped = []
    for row in raw_rows:
        meta, collection = row['metadata'], row['collection']
        if collection == 'samples':
            legacy = sample_path
            sample_id = str(meta['sample_id'])
            entry = entries[sample_id]
            targets = ['example:' + sample_id] if entry.get('file') else ['topic:' + g for g in entry.get('guide_ids', [])]
        else:
            legacy = 'wmx3_kb/grep_docs/' + ('api/' if collection == 'api_symbols' else 'guide/') + meta['relative_path']
            targets = [docs_by_source[legacy]]
            if collection == 'guides':
                for entry in example_manifest['guide_examples']:
                    if str((WORKSPACE / entry['source']).relative_to(DOC_ROOT)) == legacy:
                        if meta['char_start'] < entry['source_char_end'] and meta['char_end'] > entry['source_char_start']:
                            targets.append('example:' + entry['id'])
        original = origin_text.get(legacy)
        if original is None:
            original = (DOC_ROOT / legacy).read_text()
        if digest_file(DOC_ROOT / legacy) != meta['source_sha256']:
            raise ValueError('Vector source hash mismatch: ' + legacy)
        if not targets or any(t not in node_lookup for t in targets):
            raise ValueError('Unmapped vector row: ' + row['id'])
        mapped.append(dict(id=row['id'], collection=collection, node_ids=list(dict.fromkeys(targets)),
                           original_read_path=legacy, source_sha256=meta['source_sha256'],
                           metadata=meta))
    row_data = json.dumps(mapped, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    rows_sha = sha256(row_data).hexdigest()
    rows_file = vector_dir / (rows_sha + '.json')
    if not rows_file.exists():
        rows_file.write_bytes(row_data)

    graph_export = dict(schema=SCHEMA, sdk_version='3.7', nodes=[json.loads(n['metadata']) for n in nodes],
                        edges=edges, counts=payload['counts'])
    fingerprint = dict(schema=SCHEMA, sources=source_hashes,
                       node_records_sha256=sha256(json_text(nodes).encode()).hexdigest(),
                       graph_sha256=sha256(json_text(graph_export).encode()).hexdigest(),
                       matrix_sha256=matrix_sha, rows_sha256=rows_sha)
    snapshot = sha256(json_text(fingerprint).encode()).hexdigest()
    revision_rel = 'revisions/' + snapshot
    revision = HERE / revision_rel
    (HERE / 'revisions').mkdir(exist_ok=True)
    if not revision.exists():
        stage = Path(tempfile.mkdtemp(prefix='_build-', dir=HERE / 'revisions'))
        try:
            for path, source in source_map.items():
                target = stage / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
                assert digest_file(target) == source_hashes[path]
            save_json(stage / 'graph.json', graph_export)
            c = sqlite3.connect(stage / 'graph.sqlite3')
            c.executescript('''
                PRAGMA foreign_keys=ON;
                CREATE TABLE nodes(id TEXT PRIMARY KEY,kind TEXT,title TEXT,body TEXT,source_path TEXT,
                  legacy_source TEXT,origin_sha256 TEXT,content_sha256 TEXT,source_line_base INTEGER,
                  parent_id TEXT REFERENCES nodes(id),metadata TEXT);
                CREATE TABLE edges(src TEXT REFERENCES nodes(id),dst TEXT REFERENCES nodes(id),relation TEXT,
                  evidence TEXT,PRIMARY KEY(src,dst,relation));
                CREATE INDEX edge_in ON edges(dst);CREATE INDEX source_lookup ON nodes(legacy_source);
                CREATE TABLE memberships(topic TEXT REFERENCES nodes(id),node_id TEXT REFERENCES nodes(id),
                  is_primary INTEGER,PRIMARY KEY(topic,node_id));
                CREATE VIRTUAL TABLE search USING fts5(node_id UNINDEXED,title,body,tokenize='unicode61');
            ''')
            # Insert the root/functions first, then sources with foreign-key binding.
            nodes.sort(key=lambda n: (n['kind'] not in {'root', 'topic'}, n['kind'] != 'root', n['id']))
            for n in nodes:
                c.execute('INSERT INTO nodes VALUES (?,?,?,?,?,?,?,?,?,?,?)', tuple(n.values()))
                c.execute('INSERT INTO search VALUES (?,?,?)', (n['id'], n['title'], n['body']))
                if n['kind'] not in {'root', 'topic'}:
                    c.execute('INSERT INTO memberships VALUES (?,?,1)', (n['parent_id'], n['id']))
            for e in edges:
                c.execute('INSERT INTO edges VALUES (?,?,?,?)', (e['src'], e['dst'], e['relation'],
                          json_text({k: v for k, v in e.items() if k not in {'src', 'dst', 'relation'}})))
            for key, p in pages.items():
                if p['kind'] == 'topic':
                    for target in p.get('related_resource_ids', []):
                        c.execute('INSERT OR IGNORE INTO memberships VALUES (?,?,0)', (key, target))
            c.commit()
            assert c.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
            c.close()
            stage.rename(revision)
        except Exception:
            shutil.rmtree(stage, ignore_errors=True)
            raise
    counts = {**payload['counts'], 'nodes': len(nodes), 'edges': len(edges),
              'source_files': len(source_map)}
    manifest = dict(schema=SCHEMA, sdk_version='3.7', snapshot_sha256=snapshot,
                    revision=revision_rel, counts=counts, scope='static_document_knowledge',
                    files={'graph.sqlite3': digest_file(revision / 'graph.sqlite3'),
                           'graph.json': digest_file(revision / 'graph.json')},
                    vectors=dict(matrix=str(matrix_file.relative_to(HERE)), matrix_sha256=matrix_sha,
                                 rows=str(rows_file.relative_to(HERE)), rows_sha256=rows_sha,
                                 count=len(mapped), dimension=3072, model=origin_manifest['embedding']['model'],
                                 query_endpoint=origin_manifest['embedding']['endpoint'],
                                 source_manifest_sha256=digest_file(VECTOR_SOURCE / 'build_manifest.json'),
                                 reused=True, document_embedding_calls=0),
                    classification='Functional placement is navigation metadata; source content remains authoritative.')
    tmp = HERE / 'manifest.json.tmp'
    save_json(tmp, manifest)
    os.replace(tmp, HERE / 'manifest.json')
    result = KnowledgeBase(HERE).validate()
    save_json(HERE / 'validation.json', result)
    print(json.dumps({**result, 'document_embedding_calls': 0}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh-graph', action='store_true')
    parser.add_argument('--refresh-vectors', action='store_true')
    args = parser.parse_args()
    build(refresh_graph=args.refresh_graph, refresh_vectors=args.refresh_vectors)
