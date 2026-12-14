---
description: TFW Update — upgrade from one immutable applicable payload
---

# TFW Update — Framework Upgrade Workflow

> 🔒 **ROLE LOCK: COORDINATOR.** Apply only authorized framework/config/adapter migrations and one
> project-owned receipt. Never perform project implementation, task lifecycle work, new external
> effects, or writes before source/authority gates resolve.

## Read Contract

Root instructions are active. Until a target is pinned, this installed workflow is the only update
contract; afterward the pinned target's `update.md` governs.

| Order | Input | Checkpoint purpose | Authority |
|---|---|---|---|
| 1 | selected task/phase `status.md`, `journal/`, when task-bound | routing and lineage | task-local |
| 2 | `.tfw/project_config.yaml` → `tfw.upstream`, installed provenance/project keys; `.tfw/VERSION`; receiver `.tfw/README.md` when present | source, version, receiver purpose | installed project/config |
| 3 | operator tag or explicitly authorized immutable commit and its `.tfw/VERSION` | one target | owner/Git object |
| 4 | pinned `.tfw/.upstream/.tfw/workflows/update.md` | target algorithm | pinned target |
| 5 | intervening pinned CHANGELOG ranges and every named/applicable migration; target migration at equal version/unfinished attempt; `{major}.0.0.md` on a major crossing | migration obligations | pinned history/receiver evidence |
| 6 | `.tfw/adapters/manifest.yaml`; briefing and update-receipt templates at their gates | copies and outputs | manifest/templates |

Never read live source HEAD, unpinned target files, full changelog/common libraries or project-state
bodies. Missing/incoherent target workflow, range or required guide stops.

## Step 0 — Activation and pin

Apply root activation/routing before pinning or writing; require exact owner-direct `/tfw-update` and,
when task-bound, the actual Coordinator. Preserve legacy statuses. Add a complete routing spine only
when accountable authority supplies all five exact values; otherwise report the missing decision.
For a complete five-field carrier, preserve its actual baseline/native-gates choice and add the
paired `reporting`/`selection_ref` only after verifying the human source and immutable ceiling.
Partial original/new forms refuse; do not infer a new delegation, dialogue or owner-transfer.

For task-bound Full work, bind the actual Coordinator's own native source
range and select `.tfw/economics/README.md`. A taskless adapter update
creates no economics task; the optional helper does not gate update.

The operator names a tag or explicitly authorizes an untagged commit; `<upstream>` is `tfw.upstream`.
Remove a leftover `.tfw/.upstream/` first, disclosing it. Fetch a tag from the receiver root:

    git clone -c core.autocrlf=false -c core.attributesFile= --filter=blob:none --sparse --depth 1 --branch <tag> <upstream> .tfw/.upstream/.clone
    git -C .tfw/.upstream/.clone sparse-checkout set .tfw
    git -C .tfw/.upstream/.clone count-objects -vH

An untagged commit:

    git init .tfw/.upstream/.clone
    git -C .tfw/.upstream/.clone sparse-checkout set .tfw
    git -C .tfw/.upstream/.clone fetch --depth 1 --filter=blob:none <upstream> <SHA>
    git -C .tfw/.upstream/.clone -c core.autocrlf=false -c core.attributesFile= checkout FETCH_HEAD
    git -C .tfw/.upstream/.clone count-objects -vH

Disclose a `size-pack` above about 2 MiB as a full download. If Git rejects an option, repeat without
`--filter=blob:none`, `--sparse` and `sparse-checkout` (clone `--no-checkout`), writing only `.tfw`
by `git -C .tfw/.upstream/.clone -c core.autocrlf=false -c core.attributesFile= checkout <SHA> -- .tfw`.
Record locator, full SHA, size, the clone's `.tfw/VERSION` (a tag requires `v{VERSION}`) and a tag's
`git ls-remote <upstream> refs/tags/<tag>` line, rechecked unchanged before adapter sync. Copy the
clone's `.tfw` to `.tfw/.upstream/.tfw`; for every path in
`git -C .tfw/.upstream/.clone ls-tree -r <SHA> -- .tfw`, `git hash-object --no-filters .tfw/.upstream/<path>`
must print its blob id (paths as arguments). Then delete `.tfw/.upstream/.clone`. Version equality
or a prior receipt never proves completion.

For an authorized untagged Candidate, set installed version from target VERSION and
`tfw.installed_from` to configured upstream plus full Candidate SHA; receipt/outcome label it
untagged and never claim a release tag.

## Step 1 — Target history and authority

Read pinned target `update.md` before target writes. Verify workflow, manifest, templates, required
changelog ranges and migrations come from the same object. At equal version, re-observe target
identity, provenance, checks, receipt/cleanup/final-message state; read that version's migration entry
and unfinished/preservation records. If present, `migrations/knowledge-lifecycle.md` always applies.
For 3.3.0, read `migrations/3.3.0.md` before any already-current result. Unknown/custom installed
versions, absent guides or changelog/guide contradictions stop with a concrete next action.

Discover accountable human, task containers, checks, customizations and grants from project
evidence—never Git/OS/path/provider/model/receipt. Stable principal attribution requires an immutable
mandate or provenance need. Ask one short material question only when evidence cannot settle project
meaning, consequential choice or external effect; Update cannot create delegation or iterative
dialogue.

## Step 2 — Observe, classify, and preview

Compare installed payload with target before writes; group connected semantic effects. Update
authority covers coherent framework-owned changes and prescribed compatible migration, not new
project decisions or external effects.

Never overwrite `.tfw/knowledge_state.yaml`, `knowledge/`, `KNOWLEDGE.md`, task history, profiles,
grants, receipts, preservation attachments, root `README.md`, configured project checks or unrelated
content. Merge project config key-by-key: preserve `build.*`, scope budgets, `tfw.goal`, task containers and owner
answers; update framework-owned keys; remove only target-declared retired keys.

Classify current `.tfw/README.md`: replace a verified framework-owned copy; preserve customized,
project-purpose or frozen-citation bytes first at
`.tfw/update_receipts/legacy-readme/<sha256>/README.md`; leave an absent project North Star absent and
never inject starter quotation. Reuse identical attachment; different-byte collision stops. If
purpose remains ambiguous, ask one material question.

### Coordination-mode adoption gate

Read the pinned `migrations/coordination-modes.md` before connected coordination rule/template/
profile/adapter writes, including equal-version repair or incomplete adoption. Install compatible
consumers together; preserve historical task/phase status, selection events and authority. Apply
the guide's complete direct file/authority validation; ordinary receivers need no upstream tools,
Python or PyYAML. Actual API checks supplement it only where compatible maintainer tools exist;
they are not distributed or installed as prerequisites.
New issuance uses explicit mode plus the complete current form. An unchanged original verified
human choice may support deliberate format adoption at a safe checkpoint; an actual choice change
needs its own selection/approval. No automatic task migration or inferred mode. Classify custom/
ambiguous receivers before writes, preserve/refuse dependent conflicting rows, and verify parity,
repeat/no-diff and unrelated content. Record exact source/actions/limitations in the existing result
or update receipt; copying a profile proves no native provider trial.

### Daily prewrite gate

Exclude `extensions/daily-task/` and both Daily discovery targets from every generic payload/adapter
write. If target or receiver has any Daily payload, or Daily is selected, load the pinned target's
`extensions/daily-task/installation.md` now; classify its whole connected group against verified prior
source/receipt and current authority before Step 3. Retain only verified selected adapters; an unrelated
custom field skill is not opt-in. Preserve compatible project-selected forms, local split and history.
Custom/ambiguous canonical or entry ownership, or unresolved form selection, refuses the whole Daily
group unchanged, including dormant/no-opt-in payload. Keep refused paths excluded; independent Full
groups may proceed. Absent/verified dormant source rows may update after classification but create no
discovery entry. Preview accepted/preserved/refused rows and hashes; only the separately accepted Daily
group may write its mapped rows in Step 3. Never remove these exclusions during generic copying.

### Shared adapter targets

For a shared `AGENTS.md`, apply “Shared project instructions” from the same pinned
`workflows/init.md` before adapter writes. A shared file or skill path alone never
selects an adapter. Preserve unselected blocks and project-owned configuration.

### Feedback prewrite gate

Before Step 3, read “Feedback prewrite and installation” in the same pinned target's
`workflows/init.md`. Exclude its canonical path and both discovery paths from generic writes,
adapter sync and retirement. Classify the canonical file and deduplicated entries for the verified
selected adapters as one group. Use prior pinned bytes or a verified receipt for replacement of a
differing receiver file. Preserve/refuse the whole group on an unresolved conflict. Preview the
disposition and hashes separately from the manifest command set and the optional Daily group.

For every non-mechanical choice record fact, authority/currentness, semantic effect, permitted action
and resolving evidence. Preview groups, exclusions, preservation, migrations, checks, unresolved
choices and exact target; do not demand per-file approval already supplied by update authority.

## Step 3 — Apply connected groups

Before generic writes, read the pinned `migrations/economics-core.md` for old optional or
incomplete/equal-version transition. Include Economics by default in every selected adapter's
manifest set and connected core workflow/numeric/template/config group. Classify old/target
ownership before any dependent write; preserve custom/ambiguous rows, compatible selected cards,
Daily forms/history and unrelated neighbours. Exclude old extension sources/optional aliases from
generic overwrites, use the guide's explicit verified bridge/retirement actions, and refuse the
whole dependent group unchanged on unresolved ownership. Merge missing config registrations/
defaults without resetting selected project values. One pinned tree supplies all accepted rows;
record hashes/actions in the existing receipt. No default Economics action opts into Daily.

Copy approved pinned payload by connected group while reporting exclusions, then check copied files
raw-byte-equal to staging (the last payload check); merge config separately.
The pinned Full economics group is `.tfw/workflows/economics.md`, `.tfw/economics/` plus
`.tfw/templates/economics.md` and their changed canonical workflows/copies.
Verify all declared core group files at the pinned source and copied receiver.
Inspect receiver bytes and ownership before replacement: identical repeat is
stable; customized/conflicting economics files and existing task JSONL/report
data are preserved for the existing update authority, not silently overwritten.
Apply accepted Daily rows through its installation contract, honoring Step 2's preserved/refused paths.
Apply accepted Feedback rows with the pinned init procedure, including rechecks and partial-failure recovery.
Stop a whole group on dependency failure. Diagnostic staging/preservation is a disclosed write.
Destructive cleanup follows verified preservation and replacement only. Re-entry observes current
receiver; partial application, equal version or old receipt never closes checks/cleanup/reporting.

- **Knowledge lifecycle:** pinned guide owns reader/adapter/config/entry group. Preserve old/intended
  before-images, install mixed-compatible readers first, retire only named live keys/instructions,
  preserve historical state/topic/source meaning, and perform no every-fact conversion. Revalidate
  each field; old/intended may continue, a third value refuses. Completed identical repeat verifies
  without another promotion.
- **Active/historical containers:** pinned 3.3.0 guide owns cases/recovery. Preserve exact
  before-image and membership/digest pairs, install compatible readers, revalidate/reconcile, then
  publish config. Finish/refuse before knowledge-lifecycle adoption; never restore a whole digest map.
- **Scope budgets:** atomically map `max_files_per_phase`→`decomposition_trigger_files` and
  `max_loc`→`decomposition_trigger_loc` preserving values; retire `max_new_files` and
  `max_modified_files`; add `owner_escalation_multiplier: 2`. Mixed old/new blocks stop; historical
  task approvals retain their epoch semantics.

## Step 4 — Adapters, verification, receipt, outcome

Verify Step 2/3 Daily actions and exact Full manifest records/selected optional rows separately; record Daily
source/ref, hashes, applied/preserved/refused paths and limits in the existing immutable receipt.
Verify Feedback source and selected entries against the pin and check repeat/no-write. Record its
paths, digests, conflicts and evidence level in that receipt; leave unselected entries untouched.

At adapter sync, if a persistent coordination block changes, read `Workflow activation and routing`;
otherwise it is uncharged. Validate every manifest adapter and exact command plus the three provider
`coordinator.md` payload paths and persistent exact profile pointers. Apply exact copies or
one marker-bounded block per selected adapter. Preserve unmarked and foreign neighbors. Antigravity installs to plural
`.agents`; singular `.agent/rules` remains compatible rule location, never inferred workflow support
or deletion authority. Reject missing/extra commands, wrong roles/paths, duplicate blocks or drift;
allow retired terms only where intervening history names them.

Verify target ref/SHA/version/tag, source coherence, config/state/purpose preservation, migrations,
adapter parity, project checks, recovery/re-entry, cleanup and final-message inputs. Label pre-existing
failures, placeholders, unavailable checks and assurance limits. Source tests do not prove native
agent behavior, isolation or comprehension. At a task-bound Full return,
validate this Coordinator's own bounded numeric JSONL or typed failure
receipt and include its resolvable file/revision/hash in the ordinary
effect return. Never migrate old task records merely because Full updated.

After verification, remove `.tfw/.upstream/`/temporary source and record retained paths; before
sealing, `git ls-files -- .tfw/.upstream` must print nothing; disclose any entry. Then seal one
append-only `.tfw/update_receipts/UPDATE__<stamp>__<four-hex>.md` from the
template, recording source/provenance, groups, authority, effects, preservation, checks, cleanup,
next action and delivery state `planned/not-yet-observed`. Never overwrite or later rewrite it.

Finally open the briefing template and render completion/noncompletion, verified benefit,
preservation/limitation and next action from the sealed receipt. Never claim delivery/comprehension,
modify an unrelated repository/service, expose secrets, or treat prompt/echo/hash checks as proof of
filesystem/network containment.
