#!/usr/bin/env python3
"""Preview catalog changes and cross-branch duplicate candidates from committed Git objects."""
import argparse
from collections import Counter
from functools import lru_cache
import io
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace

from audit_duplicates import Audit, SUBJECT_TYPES
from markdown_graph import ROOT, load_graph


def git(*args, data=None):
    return subprocess.run(["git", *args], cwd=ROOT, input=data, stdout=subprocess.PIPE,
                          check=True).stdout


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


@lru_cache(maxsize=3)
def snapshot(revision):
    paths = {}
    for entry in git("ls-tree", "-rz", revision, "--", "data/shared.json", "concepts").split(b"\0"):
        if entry:
            header, name = entry.split(b"\t", 1)
            path = Path(name.decode())
            if path == Path("data/shared.json") or (path.parent == Path("concepts") and path.suffix == ".md"):
                paths[ROOT / path] = header.split()[2]
    stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(oid + b"\n" for oid in paths.values())))
    captured = {}
    for path, oid in paths.items():
        actual, kind, size = stream.readline().split()
        if actual != oid or kind != b"blob":
            raise ValueError(f"Expected catalog blob at {revision}:{path}")
        captured[path] = stream.read(int(size)).decode()
        if stream.read(1) != b"\n":
            raise ValueError("Incomplete Git object stream")
    graph = load_graph(ROOT, captured=captured)
    index = {node["id"]: node for node in graph["@graph"]}
    if len(index) != len(graph["@graph"]):
        raise ValueError(f"Duplicate stable IDs at {revision}")
    return index, graph["@context"]


def fields(before, after):
    return sorted(k for k in before.keys() | after.keys()
                  if k not in before or k not in after or before[k] != after[k])


def changes(base, target, incoming):
    rows = []
    for key in sorted(base.keys() | target.keys() | incoming.keys()):
        b, t, i = (side.get(key) for side in (base, target, incoming))
        if b == t == i:
            continue
        if t == i:
            status = "same-change"
        elif b == t:
            status = "incoming-only"
        elif b == i:
            status = "target-only"
        else:
            status = "diverged"
        rows.append(dict(id=key, status=status, basePresent=b is not None,
                         targetPresent=t is not None, incomingPresent=i is not None,
                         targetFields=fields(b or {}, t or {}), incomingFields=fields(b or {}, i or {})))
    return rows


def candidates(base, target, incoming):
    original, left, right = (Audit(SimpleNamespace(index=index, extra={}))
                             for index in (base, target, incoming))

    def changed(audit, index):
        return {key for key in audit.subjects
                if index[key] != base.get(key) or audit.features[key] != original.features.get(key)}

    changed_left = changed(left, target)
    changed_right = changed(right, incoming)
    pairs = []
    for i in right.subjects:
        targets = left.subjects if i in changed_right else sorted(changed_left)
        for t in targets:
            # A pair already coexisting unchanged on the same side is still
            # reviewable when either record or its interface changes.
            if t == i or SUBJECT_TYPES[target[t]["type"]] != SUBJECT_TYPES[incoming[i]["type"]]:
                continue
            reasons = []
            if left.names[t] & right.names[i]:
                reasons.append("shared name")
            for channel in ("description", "basis", "interface"):
                a, b = left.features[t][channel], right.features[i][channel]
                if a and b and len(a & b) / len(a | b) >= 0.75:
                    reasons.append(channel + " token overlap >= 75%")
            if reasons:
                pairs.append(dict(target=t, incoming=i, reasons=reasons))
    return pairs


def lean_changes(base, revision):
    paths = git("diff", "--name-only", "-z", base, revision, "--", "lean").split(b"\0")
    return [path.decode() for path in paths if path]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("incoming")
    args = parser.parse_args()
    try:
        target, incoming = map(commit, (args.target, args.incoming))
        bases = git("merge-base", "--all", target, incoming).decode().splitlines()
        if len(bases) != 1:
            raise ValueError("A unique common ancestor is required")
        snapshots = [snapshot(x) for x in (bases[0], target, incoming)]
        indexes, contexts = zip(*snapshots)
        rows = changes(*indexes)
        pairs = candidates(*indexes)
        report = dict(base=bases[0], target=target, incoming=incoming,
                      counts=dict(Counter(r["status"] for r in rows)), candidateCount=len(pairs),
                      targetContextChanged=contexts[0] != contexts[1],
                      incomingContextChanged=contexts[0] != contexts[2],
                      targetLeanPaths=lean_changes(bases[0], target),
                      incomingLeanPaths=lean_changes(bases[0], incoming),
                      records=rows, candidatePairs=pairs)
        print(json.dumps(report, indent=2))
    except (KeyError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"Cannot preview catalog revisions: {exc}\n")


if __name__ == "__main__":
    main()
