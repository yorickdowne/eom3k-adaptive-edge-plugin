#!/usr/bin/env python3
"""Count JSON tokens in compiled plugin.json files.

The EOM3K (firmware v2.1.0-rc.1) silently refuses plugins above roughly 1215 tokens:
1213 loaded, 1222 did not. Plugins close under the limit loaded but failed at run time,
so stay well below it. A token is every object, array, string, number, bool and key,
the way a jsmn-style parser counts them.

Usage: token-count.py path/to/plugin.json [...]
"""
import json
import sys

LIMIT = 1215
BUDGET = 1000


def tokens(value):
    if isinstance(value, dict):
        return 1 + sum(1 + tokens(v) for v in value.values())
    if isinstance(value, list):
        return 1 + sum(tokens(v) for v in value)
    return 1


assert tokens({"a": [1, "b"]}) == 5  # object, key, array, 1, "b"

status = 0
for path in sys.argv[1:]:
    with open(path) as f:
        n = tokens(json.load(f))
    verdict = "ok" if n <= BUDGET else ("NEAR LIMIT" if n <= LIMIT else "OVER LIMIT")
    print(f"{n:6} tokens  {verdict:10}  {path}")
    if n > BUDGET:
        status = 1
sys.exit(status)
