"""Enforce PenNet by Silent Siren on paths and text without rewriting evidence."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import PurePosixPath
import re
import subprocess
import sys

# Accept machine separators in the search so spelling variations cannot slip in.
LEGACY = re.compile(rb"market[ ._\t-]*sys", re.IGNORECASE)
# Preserve only the exact compatibility tokens already in the same file.
TECHNICAL = re.compile(rb"\b" + LEGACY.pattern + rb"(?:_node_id\b|bench(?=/))", re.IGNORECASE)
# One pre-migration evidence line in the pending recovery notes. Bind it to
# its original file and bytes without publishing a private backup location.
EVIDENCE = {b"docs/startup-recovery-070.md": "124dce843a5beb952552d741f3b223be2c0f5f5768ab28319f2474d941cc5947"}
IDENTITY = {
    b"README.md": b"# PenNet by Silent Siren",
    b"AGENTS.md": b"- The product is **PenNet**. The company is **Silent Siren**.",
}


def git(*args):
    return subprocess.check_output(["git", *args])


def entries(revision):
    """Return path -> blob ID, reading the index when no revision is supplied."""
    if revision:
        raw = git("ls-tree", "-rz", revision)
    else:
        raw = git("ls-files", "--stage", "-z")
    entries_by_path = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, second, third = meta.split()
        if not revision and third != b"0":
            raise SystemExit("Resolve the unmerged index before checking naming.")
        # A gitlink records a commit in another repository, not a local blob.
        entries_by_path[path] = None if mode == b"160000" else (third if revision else second)
    return entries_by_path


def blob(oid):
    return git("cat-file", "blob", oid.decode("ascii")) if oid else b""


def lines(data):
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        data = data.decode("utf-16", errors="replace").encode()
    if b"\0" in data:
        return []
    return data.splitlines()


def folders(path):
    return PurePosixPath(path.decode("utf-8", errors="surrogateescape")).parents


def inspect(base, candidate):
    previous = entries(base)
    current = entries(candidate)
    existing_dirs = {parent for path in previous for parent in folders(path)}
    problems = []
    for path, phrase in IDENTITY.items():
        if not any(line.startswith(phrase) for line in lines(blob(current.get(path)))):
            problems.append(f"{path.decode()} needs the PenNet by Silent Siren declaration")
    for path, oid in current.items():
        if path in previous and previous[path] == oid:
            continue
        label = path.decode("utf-8", errors="replace")
        # A new child of a compatibility directory does not rename its parent.
        if path not in previous and (
            LEGACY.search(path.split(b"/")[-1])
            or any(parent not in existing_dirs and LEGACY.search(parent.name.encode(
                "utf-8", errors="surrogateescape")) for parent in folders(path))
        ):
            problems.append(f"{label!r} introduces an old name in a path")
        data = lines(blob(oid))
        if not any(LEGACY.search(line) for line in data):
            continue
        before = lines(blob(previous.get(path)))
        allowed = Counter(line for line in before if LEGACY.search(line))
        tokens = Counter(token for line in before for token in TECHNICAL.findall(line))
        evidence = EVIDENCE.get(path)
        for number, line in enumerate(data, 1):
            if not LEGACY.search(line):
                continue
            tokens.subtract(TECHNICAL.findall(line))
            if any(n < 0 for n in tokens.values()):
                problems.append(f"{label!r} line {number} adds a compatibility identifier")
                break
            if not LEGACY.search(TECHNICAL.sub(b"", line)):
                continue
            if allowed[line]:
                allowed[line] -= 1
                if evidence and sha256(line).hexdigest() == evidence:
                    evidence = None
            elif evidence and sha256(line).hexdigest() == evidence:
                evidence = None
            else:
                problems.append(f"{label!r} line {number} introduces an old name")
    return problems, len(current)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="reviewed Git revision to compare against")
    parser.add_argument("--committed", action="store_true", help="check HEAD instead of staged changes")
    args = parser.parse_args()
    if args.committed and not args.base:
        parser.error("--committed requires --base")
    problems, count = inspect(args.base or "HEAD", "HEAD" if args.committed else None)
    if problems:
        for problem in problems[:30]:
            print(problem, file=sys.stderr)
        print(f"{len(problems)} naming issue(s). Use PenNet for the product and Silent Siren for the company.", file=sys.stderr)
        return 1
    print(f"PenNet naming passed across {count} Git paths.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
