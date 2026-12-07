# WMX3 SDK 3.7 Project Reference

The current edition is `sdk37-r3`. The project targets SDK 3.7.

## Reference Contents

- [Revision log](CHANGES.md)
- API and type reference in `wmx3_kb/grep_docs/api/`.
- Usage and compilation checks in `wmx3_kb/grep_docs/guide/`.
- C++ examples in `SampleCode/WMX3API_MCEval_Samplecodes_cpp.txt`.

All experiments use the same documentation version. Each experiment retains its own compilation and execution evidence.
Historical editions, the original manual, and the source audit are stored in `archive/wmx3_version_unification_20261116/docs/wmx3_sdk37_compat`.

## Rebuild and Verify

Run the following commands in the `agent-docs` environment.

```bash
python tools/documentation/build_wmx3_sdk37_compat.py --check
python tools/documentation/build_wmx3_sdk37_compat.py --output /tmp/wmx3-sdk37-rebuild
```
