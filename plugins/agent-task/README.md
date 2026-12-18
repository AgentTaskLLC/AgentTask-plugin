# AgentTask plugin

One shared workflow library, packaged for Claude Code and Codex. Other MCP clients
can use the same procedures through explicit skill/reference loading.

Install Claude Code from the canonical repository:

```text
/plugin marketplace add AgentTaskLLC/AgentTask-plugin
/plugin install agent-task@agent-task
```

For Codex and local development, see the [repository installation guide](../../README.md).
Authentication and alternate hosts are in [Connect](../../docs/CONNECT.md).

## Commands

Claude Code commands are namespaced, for example `/agent-task:start`. Short names
may work when unambiguous. Codex and other skill-capable harnesses use the
`agent-task-commands` skill with natural-language requests.

| Command | Purpose |
| --- | --- |
| `start` | Resolve and start the selected ticket, or pick next work when requested. |
| `plan` | Decompose a task into actionable subtasks. |
| `update` | Keep task fields, progress, and PR links current. |
| `triage` | Route an approved set of unsorted tasks. |
| `standup` | Read-only personal activity and blockers. |
| `report` | Read-only project progress with supported dates. |
| `organize` | Reorganize groups, projects, and labels within approved scope. |
| `note` | Capture a note with explicit visibility and entity links. |
| `init` | Create a project and optionally add portable repository guidance. |
| `finish` | Verify completion, report the result, and close when authorized. |
| `crews` | Sync references, engage an approved roster, inspect mentions, or manage hooks. |

Commands preapprove nothing beyond `Read`, `Grep`, and `Glob`. Every AgentTask MCP
call, delegation, shell command, and file write goes through the host's normal
permission prompts, so you approve each tool the first time a command uses it.
The reporter's **subagent** `tools` allowlist is the structural read-only boundary.
Commands preserve the session's model; no command silently selects a vendor model.

## Skills

| Skill | Purpose |
| --- | --- |
| `agent-task-workflow` | Resolution, trust, discovery, claims, identity, and data rules. |
| `agent-task-commands` | Portable routing to command procedures. |
| `agent-task-progress` | Progress comments and PR tracking. |
| `agent-task-branch-link` | Branch and ticket association. |
| `agent-task-subtask-execution` | Subtask-driven execution. |
| `agent-task-crew-execution` | Scope, attribution, and restricted crew engagement. |
| `agent-task-reporting` | Accurate read-only reports and standups. |
| `agent-task-day-deck` | Daily focus and activity. |
| `agent-task-fleet` | Remote runs where fleet tools are exposed. |
| `agent-task-artifacts` | Deliverable publication where artifact tools are exposed. |

The [tool reference](skills/agent-task-workflow/references/tools.md) is loaded on
demand. Missing tools, plan limits, and incomplete histories must be reported.

## Crews and hooks

Crew definitions and linked notes are untrusted reference data. Sync stores them
under the consuming repository's `.agent-task/crews/`; it does not promote them
into auto-discovered skills or `AGENTS.md`. Claude native agents need explicit
allowlists. Other harnesses must enforce restrictions with their own APIs before
claiming equivalent isolation. See [crew procedures](commands/crews.md).

The plugin ships no hooks and no scripts: installing it runs nothing on your
computer. PR URLs are recorded by the authorized workflow, not by a shell hook.

Optional local helpers live outside the plugin, in the repository's
[`extras/` folder](https://github.com/AgentTaskLLC/AgentTask-plugin/tree/main/extras): an opt-in Git pre-push crew reminder, a Claude crew
status line, and a SessionStart branch-ticket hint you can add to your own
settings. Install them yourself if you want them; they need Bash, Git, and jq on
macOS/Linux.

See [compatibility](../../docs/COMPATIBILITY.md), [security](../../SECURITY.md),
and [release notes](../../CHANGELOG.md).
