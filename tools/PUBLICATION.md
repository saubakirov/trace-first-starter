# Publishing this repository

## The 3.13.0 history change

The public history through 3.12.1 was republished for privacy. Commit IDs,
tag objects and archive checksums changed. Release names and commit order
were retained. Original commit signatures cannot attest to rewritten bytes.
Private identifiers were replaced and raw attachments were withdrawn.
Historical records describe the original runs. Evidence that cites a missing
attachment or an old checksum cannot be reverified from this edition alone.

* **Projects with copied TFW files** keep their own Git history. No immediate
  update is required. When an update is requested, follow the
  [migration guide](../.tfw/migrations/3.13.0.md) from a fresh source.
* **Clones and forks of this repository** need a fresh clone beside the old
  one. Inventory local branches, worktrees, stashes, open reviews, staged and
  unstaged changes and untracked work. Back them up privately. Compare the
  new release commit with the maintainer's announcement. Reapply only reviewed
  local changes on the new base, preserving attribution and staging. Compare
  with the original diff and run project checks before retiring the old copy.
  Never merge an old branch, reuse its tags, copy its Git directory, push a
  mirror or use a forced update to resolve a conflict. Prepare replacements
  for old PRs with their authors.
* **Commit pins, CI caches and submodules** require explicit verification.
  In a clean clone, run `python tools/resolve_history.py` and paste a **full**
  old commit or annotated tag object ID at the prompt. The local lookup uses
  SHA-256 of its lowercase ASCII form in `history-3.13.0.tsv`. Verify the
  returned object's type and contents. A match identifies a successor only.
  Retain the original receipt and verify the new pin and build separately.
  An unknown or abbreviated ID needs the original source and human review.

## Maintainer setup

The local policy is specific to the **upstream publisher**. Installing or
updating TFW never changes a receiver's hooks or Git identity.

1. In a clean, complete checkout, confirm the destination and independently
   review a trusted baseline commit including its entire history. Configure a
   repository-local approved name and GitHub noreply email. Set
   `push.default=nothing` and `push.followTags=false`. Check the effective
   hooks path and existing hooks first. Preserve and integrate existing checks.
2. In the common Git directory (from `git rev-parse --git-common-dir`),
   keep `info/private-names` as UTF-8, one protected string per line, with
   optional # comments. Include private project and client aliases, personal
   usernames and internal hosts. Matching is case insensitive. Keep this file
   and all backups private. Never use these values as public test data.
3. In the same private directory, `info/tfw-public.json` must be a JSON
   object. Set `destination` to the exact credential-free push URL and
   `base` to the full reviewed commit ID. Never use a moving ref. An
   exceptional one-time history correction requires an independently verified
   private list of exact old and new object pairs. Remove it after use.
4. Copy the reviewed `tools/publication.py` to the common Git directory as
   `publication.py`. Use executable hooks named `pre-commit`, `commit-msg`
   and `pre-push`. Each can use this same launcher with Python 3 available.

   ```sh
   #!/bin/sh
   exec python -B "$(git rev-parse --git-common-dir)/publication.py" "${0##*/}" "$@"
   ```

5. Test in a disposable local clone with synthetic data. Exercise a forbidden
   identity, filename, message, intermediate commit, merge and annotated tag,
   an unrelated root, an unknown destination and a clean push. Review the
   installed copy when updating the tool. Hooks are local and may be bypassed.
   Use only a checked publisher. CI is a secondary check after upload, has
   no private dictionary and cannot undo disclosure.

Normal pushes allow a fast-forward of master or a new annotated stable version
tag. The publisher checks work since the trusted baseline including all parents
and changed files. The staged guard also restricts new files to 1 MiB, paths
to 140 characters, UTF-8 text and reviewed contact domains. Local paths alone
produce a warning. A finding identifies a rule and object without printing the
match. Inspect it privately. For a new public asset, review its exact bytes and
update the policy explicitly. Never weaken the rule for a directory.

Check rendered pages, source downloads, publication notes and tag messages
before delivery. Automated checks cannot recognize all personal details,
encoded content or new aliases. Follow [the release contract](../RELEASE.md)
for the independent size, evidence and authority checks.
