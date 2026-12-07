"""Command-line entry point for the WMX3 functional knowledge package."""
import argparse
import json
import sys
from knowledge_base import KnowledgeBase, KnowledgeError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('validate')
    commands.add_parser('info')
    search = commands.add_parser('search')
    search.add_argument('query')
    search.add_argument('--kind', default='all', choices=['all', 'topic', 'api', 'type', 'guide', 'sample', 'document'])
    search.add_argument('--mode', default='keyword', choices=['keyword', 'semantic', 'hybrid'])
    search.add_argument('--function')
    search.add_argument('--limit', type=int, default=5)
    expand = commands.add_parser('expand')
    expand.add_argument('node_id')
    expand.add_argument('--relation')
    expand.add_argument('--direction', default='both', choices=['both', 'in', 'out'])
    expand.add_argument('--offset', type=int, default=0)
    expand.add_argument('--limit', type=int, default=20)
    read = commands.add_parser('read')
    read.add_argument('node_id')
    read.add_argument('--offset', type=int, default=1)
    read.add_argument('--limit', type=int, default=120)
    args = vars(parser.parse_args())
    command = args.pop('command')
    kb = KnowledgeBase()
    try:
        result = kb.manifest if command == 'info' else getattr(kb, command)(**args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    finally:
        kb.close()


if __name__ == '__main__':
    try:
        main()
    except (KnowledgeError, ValueError, OSError) as exc:
        print(json.dumps({'status': 'error', 'error': str(exc)}, ensure_ascii=False))
        sys.exit(1)
