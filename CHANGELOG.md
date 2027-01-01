# Changelog

## Unreleased

### Fixed

- The `agent-task-commands` skill carries its nine procedures in its own `references/` folder,
  so it works when installed as a single skill. The slash commands stay where they were.
- `agent-task-crew-execution` no longer points to a file outside its folder.
- `triage` follows the current `suggest_group` result (`route`), and `update` no longer suggests
  batch creation of subtasks, which the server does not offer.

### Added

- Validation that every skill is complete inside its own folder and that the command copies match
  their originals.

## 0.5.0 - 2026-12-18

### Changed

- The installed plugin now ships only Markdown, JSON, and its icon, to meet the Claude
  directory policy for organizations that are not Verified. Installing it runs nothing on
  your computer.
- Commands preapprove only `Read`, `Grep`, and `Glob`. AgentTask MCP tools and delegation
  now go through the host's normal permission prompts the first time a command uses them.

### Moved

- The Git pre-push crew reminder, the Claude crew status line, and the SessionStart branch
  ticket hint moved from the plugin to the repository's `extras/` folder. They still work,
  but you install them by hand; see `extras/README.md`.

### Removed

- The bundled SessionStart hook (`hooks/hooks.json`). Add `extras/session-start` to your own
  settings to keep the branch ticket hint.

## 0.4.1 - 2026-12-18

### Added

- Directory listing assets: a 1024 px square icon at `.claude-plugin/icon.png` and
  `privacyPolicyUrl` in the plugin manifest, both required by the Claude directory.

## 0.4.0 - 2026-09-08

### Added

- Native Codex manifest and repository marketplace alongside Claude Code.
- Portable command routing and dedicated reporting, DayDeck, fleet, and artifact skills.
- Client-specific OAuth/API-key configuration generation for Claude, Codex, Cursor, and VS Code.
- Read-only Claude reporter and local SessionStart ticket hint shared with compatible Codex versions.
- Structural validation, local link checks, shell regression coverage, and CI.
- Security, contribution, compatibility, and release documentation.

### Fixed

- Commands name the AgentTask MCP tools they call. Previously every command preapproved only
  `Read, Grep, Glob`, which left no command able to reach the MCP server it drives.
- `report` and `standup` allow `Task`, so the documented delegation to the bundled reporter can
  actually be authorized; both remain denied every mutating tool.
- Command tool validation enforces rules (deny shell, file writes, foreign MCP servers, wildcards;
  read-only commands deny mutating tools) instead of one frozen literal string. Scoped grants such
  as `Bash(...)` are matched on the tool name, so a narrowed grant cannot smuggle a denied tool past
  the check.
- CI shell prerequisite check fails on a missing tool and names it; `command -v a b c` exited 0 even
  when a tool was absent.
- Workflow skill line budget tracks the achieved size rather than the pre-split one.
- Git hook installer recognizes the 0.3.0 marker line, so upgrading no longer requires `--force` and
  `uninstall` no longer refuses the project's own hook.
- Repository scripts read and write with an explicit UTF-8 encoding rather than the platform locale.
- Malformed Markdown link tokens are reported per file instead of aborting validation.
- Live code/UUID resolution, OAuth-only member identity, task selection, and report dates.
- Tool discovery moved to on-demand references; no fixed live-tool count.
- Git hook silence, empty-repository gating, foreign-hook preservation, and unique backups.
- Status-line workspace selection and safe handling of invalid input.
- Canonical installation instructions and stale documentation links.

### Changed

- Git helpers moved from `hooks/` to `git-hooks/`; update direct script references.
  Existing installed Git hooks are not modified automatically: reinstall to adopt fixes.
- Crew data remains untrusted reference material; new sync procedures no longer
  promote linked notes into auto-discovered skills or inherit all execute-mode tools.
  Existing generated agents/skills require review; they are not silently rewritten.
- OAuth remains header-free. API-key and custom-host configuration is user-owned;
  the shared bundled endpoint does not interpolate environment variables.
- The Claude manifest is the version source; Codex metadata is generated and checked.

## 0.3.0

- Production endpoint, crew workflows, and marketplace metadata.

## 0.2.1

- Claim provenance and plugin metadata updates.
