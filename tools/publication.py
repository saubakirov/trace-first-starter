#!/usr/bin/env python3
"""Local publication checks for this repository. See tools/PUBLICATION.md."""
import base64
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

os.environ.update(GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
OID = re.compile(r"[0-9a-f]{40}")
ZERO = "0" * 40
MAIL = re.compile(r"(?<![\w.+-])[\w.%+-]+@([\w.-]+\.[a-z]{2,})(?![\w-])", re.I)
SAFE = {"users.noreply.github.com", "example.org", "example.net", "example.com"}
LOCAL = re.compile(r"(?:[a-z]:[\\/]+(?:users|projects|temp)[\\/]|/(?:users|home)/[^/\s]+/)", re.I)
OPAQUE = re.compile(r"\.(?:zip|tar|gz|tgz|xz|7z|rar|bundle|pyc|raw|bin|exe|dll|whl|jar|db|sqlite|nul|z|pdf)$", re.I)
LIMIT = 1024 * 1024


def refuse(rule, location="policy"):
    sys.exit(f"Publication blocked ({rule}, {location}). Review locally.")


def git(*args, data=None):
    return subprocess.run(["git", *args], input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, check=True).stdout


def value(*args):
    return git(*args).decode().strip()


def oid(s):
    if not OID.fullmatch(s) or s == ZERO:
        refuse("invalid object or deletion")
    return s


def check_mail(address, where):
    if address.casefold() in {"noreply@github.com", "noreply@anthropic.com"}:
        return
    domain = address.casefold().rpartition("@")[2]
    if domain not in SAFE and not domain.endswith(".invalid"):
        refuse("contact", where)


class Guard:
    def __init__(self, public=False):
        self.warned = False
        self.names = []
        if not public:
            info = Path(value("rev-parse", "--git-common-dir")) / "info"
            self.policy = json.loads((info / "tfw-public.json").read_text(encoding="utf-8"))
            names = (info / "private-names").read_text(encoding="utf-8-sig")
            self.names = [n.strip().casefold() for n in names.splitlines()
                          if n.strip() and not n.lstrip().startswith("#")]
            if not self.names:
                refuse("empty dictionary")

    def text(self, data, where):
        self.plain(data, where)
        if b"%" in data:
            self.plain(unquote(data.decode("utf-8")).encode(), where)
        for token in re.findall(rb"[A-Za-z0-9+/_-]{48,}={0,2}", data):
            if len(token) >= 640:
                refuse("embedded attachment", where)
            try:
                decoded = base64.urlsafe_b64decode(token + b"===")
            except ValueError:
                continue
            self.plain(decoded.decode("utf-8", "replace").replace("\0", " ").encode(), where)

    def plain(self, data, where):
        if b"\0" in data:
            refuse("binary", where)
        s = data.decode("utf-8").casefold()
        if any(n in s for n in self.names):
            refuse("private identifier", where)
        if "@" in s:
            for match in MAIL.finditer(s):
                check_mail(match.group(), where)
        if not self.warned and LOCAL.search(s):
            print("Local path detected. Review before publication.", file=sys.stderr)
            self.warned = True

    def identity(self, data, where):
        self.text(data, where)
        match = re.search(rb"<([^<>]+)> \d+ [+-]\d{4}$", data)
        if not match:
            refuse("missing identity", where)
        check_mail(match[1].decode(), where)

    def changes(self, raw):
        items = iter(raw.rstrip(b"\0").split(b"\0") if raw else [])
        blobs = {}
        for header in items:
            path = next(items)
            _, mode, _, obj, status = header.split()
            if status == b"D":
                continue
            h = oid(obj.decode())
            where = "blob " + h[:12]
            self.text(path, where)
            name = path.decode()
            if Path(name).name in {"private-names", "tfw-public.json", ".user_preferences.md"}:
                refuse("local settings", where)
            if mode == b"160000" or OPAQUE.search(name):
                refuse("unreviewed attachment", where)
            if len(name) > 140:
                refuse("long path", where)
            blobs[h] = where
        self.objects(blobs)

    def objects(self, ids):
        if not ids:
            return
        with subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as process:
            try:
                for h in ids:
                    process.stdin.write((oid(h) + "\n").encode())
                    process.stdin.flush()
                    obj, kind, size = process.stdout.readline().split()
                    where = kind.decode() + " " + h[:12]
                    if obj.decode() != h or int(size) > LIMIT:
                        refuse("object size or identity", where)
                    body = process.stdout.read(int(size))
                    if len(body) != int(size) or process.stdout.read(1) != b"\n":
                        refuse("incomplete read", where)
                    self.text(body, where)
                    if kind in (b"commit", b"tag"):
                        header = body.partition(b"\n\n")[0].splitlines()
                        fields = (b"author ", b"committer ") if kind == b"commit" else (b"tagger ",)
                        if kind == b"commit" and not any(x.startswith(b"parent ") for x in header):
                            refuse("unrelated history", where)
                        for prefix in fields:
                            line, = [x for x in header if x.startswith(prefix)]
                            self.identity(line, where)
                    elif kind != b"blob":
                        refuse("object type", where)
            finally:
                process.stdin.close()
            if process.wait():
                refuse("object read")

    def history(self, base, tip):
        oid(base)
        oid(tip)
        if value("rev-parse", "--is-shallow-repository") != "false":
            refuse("shallow history")
        git("merge-base", "--is-ancestor", base, tip)
        commits = value("rev-list", tip, "^" + base).splitlines()
        self.objects(commits)
        if commits:
            self.changes(git("diff-tree", "--stdin", "-r", "-m", "--root", "--no-commit-id",
                             "--no-renames", "--raw", "--no-abbrev", "-z",
                             data=("\n".join(commits) + "\n").encode()))

    def push(self, destination):
        p = self.policy
        if destination != p["destination"]:
            refuse("destination")
        for line in sys.stdin:
            local, new, target, old = line.split()
            oid(new)
            self.text((local + " " + target).encode(), "ref")
            if p.get("transition", {}).get(target) == [old, new]:
                continue
            if target == "refs/heads/master":
                if old == ZERO:
                    refuse("missing branch")
                git("merge-base", "--is-ancestor", oid(old), new)
            elif re.fullmatch(r"refs/tags/v\d+\.\d+\.\d+", target) and old == ZERO:
                if value("cat-file", "-t", new) != "tag":
                    refuse("annotated tag required")
                self.objects([new])
                header = git("cat-file", "tag", new).partition(b"\n\n")[0].splitlines()
                if b"type commit" not in header or ("tag " + target[10:]).encode() not in header:
                    refuse("tag target")
            else:
                refuse("unexpected ref or replacement")
            self.history(p["base"], value("rev-parse", new + "^{commit}"))


def main(mode, *args):
    guard = Guard(public=mode == "public-check")
    if mode == "pre-commit":
        for key in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
            guard.identity(git("var", key).strip(), "identity")
        guard.changes(git("diff", "--cached", "--no-renames", "--raw", "--no-abbrev", "-z"))
    elif mode == "commit-msg":
        guard.text(Path(args[0]).read_bytes(), "commit message")
    elif mode == "pre-push":
        guard.push(args[1])
    elif mode == "public-check":
        guard.history(*args)
    else:
        refuse("unknown check")


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except Exception:
        refuse("incomplete check")
