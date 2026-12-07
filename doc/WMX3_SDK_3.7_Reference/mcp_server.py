"""Small stdio MCP server for the read-only WMX3 knowledge tools."""
import json
from pathlib import Path
import sys

from knowledge_base import KnowledgeBase


def main():
    kb = KnowledgeBase()
    schemas = json.loads(Path(__file__).with_name('tools.json').read_text())
    try:
        for line in sys.stdin:
            if not line.strip():
                continue
            request = None
            try:
                request = json.loads(line)
                identity, method, params = request.get('id'), request.get('method'), request.get('params', {})
                if 'id' not in request:
                    continue
                if method == 'initialize':
                    requested = params.get('protocolVersion')
                    version = requested if requested in {'2024-11-05', '2025-03-26', '2025-06-18'} else '2024-11-05'
                    result = {'protocolVersion': version, 'capabilities': {'tools': {}},
                              'serverInfo': {'name': 'wmx3-functional-knowledge', 'version': '1.0.0'}}
                elif method == 'ping':
                    result = {}
                elif method == 'tools/list':
                    result = {'tools': schemas['tools']}
                elif method == 'tools/call':
                    try:
                        value = kb.call(params['name'], params.get('arguments', {}))
                        result = {'content': [{'type': 'text', 'text': json.dumps(value, ensure_ascii=False)}], 'isError': False}
                    except Exception as exc:
                        # No provider response bodies or credentials enter tool output.
                        message = str(exc) if isinstance(exc, (ValueError, TypeError)) else 'Tool request failed'
                        result = {'content': [{'type': 'text', 'text': json.dumps({'status': 'error', 'error': message})}], 'isError': True}
                else:
                    print(json.dumps({'jsonrpc': '2.0', 'id': identity,
                                      'error': {'code': -32601, 'message': 'Method not found'}}), flush=True)
                    continue
                print(json.dumps({'jsonrpc': '2.0', 'id': identity, 'result': result}, ensure_ascii=False), flush=True)
            except Exception:
                print(json.dumps({'jsonrpc': '2.0', 'id': request.get('id') if isinstance(request, dict) else None,
                                  'error': {'code': -32600, 'message': 'Invalid request'}}), flush=True)
    finally:
        kb.close()


if __name__ == '__main__':
    main()
