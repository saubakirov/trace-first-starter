# OpenCode adapter

Use OpenCode to continue a task from its project files. Select `opencode` in Full
`/tfw-init` or use Adapter Attach/Repair in an existing TFW project. Before the commands
exist, ask the agent to follow `.tfw/workflows/init.md` for that selection. An existing
task keeps its authority, choices and return route. Changing tools alone cannot transfer
a role or authorize reading another session.

## Install or repair

1. Check [project instructions](https://opencode.ai/docs/instructions/) first. Adding
   `AGENTS.md` disables automatic fallback to the adjacent `CLAUDE.md`. Check the effective
   configuration, including JSONC and any existing `instructions`. If required rules
   would disappear, agree on their source before installing the adapter. For example,
   include a shared `PROJECT.md` in `instructions`. Include `CLAUDE.md` itself only when
   appropriate. Keep Claude-specific routing confined to Claude Code. Preserve other
   entries and change project-owned configuration only with owner approval.
2. For a missing root `AGENTS.md`, create it with the selected block(s). For an existing
   file replace only the selected, complete `TFW:OPENCODE` range. If it is missing,
   even in a Codex project, preserve the file and ask the operator to insert the block
   once. Rerun repair after insertion. Never claim a partial installation as complete.
3. Copy each manifest workflow to `.opencode/commands/tfw-{command}.md`. Preserve
   unrelated files. Check exact command names, canonical bytes, roles and the managed
   range. Repeat with no changes. Check for conflicting command definitions in effective
   settings and other discovery roots. File equality alone cannot prove which entry runs.
4. Verify discovery in the target client. With an authorized task, invoke `/tfw-plan`
   with its ID and verify the complete workflow and argument reach the intended session.
   A received prompt establishes delivery only. Check actual role behavior separately.

## How OpenCode reads the files

[Commands](https://opencode.ai/docs/commands/) use the Markdown body after frontmatter.
The workflows supply only a description. Without placeholders, OpenCode appends nonempty
arguments after a blank line. Check new workflows for `$ARGUMENTS`, numbered placeholders
and shell substitutions such as `` !`cmd` `` before distribution. Treat a changed expansion
as a compatibility issue. Keep command copies byte-identical and resolve links relative
to the canonical workflow.

[Skills](https://opencode.ai/docs/skills/) may also be discovered in `.agents/skills/`
and `.claude/skills/`. Feedback uses the shared `.agents` entry. A visible skill from
another adapter does not select it. Daily has no OpenCode entry.

## Limits

OpenCode uses the common coordination rules. There is no OpenCode Coordinator profile
or native usage collector. The standard `/tfw-economics` command preserves an active
Role Lock and can analyze received evidence. Record unavailable measurement under the
common economics rules. Check native delegation and independent review before relying
on either.
