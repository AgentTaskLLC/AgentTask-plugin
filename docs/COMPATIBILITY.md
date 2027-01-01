# Harness compatibility

The portable contract is the hosted Streamable HTTP MCP service plus shared
`SKILL.md` instructions. Native commands, hook events, agent definitions, and
credential interpolation are adapter details.

| Surface | Claude Code | Codex | Cursor / VS Code | Other MCP clients |
| --- | --- | --- | --- | --- |
| MCP tools | Bundled OAuth connection | Bundled OAuth connection | Generated user config | Configure endpoint natively |
| Shared skills | Native discovery | Native discovery | Load with supported skill mechanisms | Explicit references where supported |
| Workflow entry points | Namespaced slash commands | Natural language via command skill | Shared procedures | Shared procedures |
| Restricted reporter | Bundled native subagent | Reporting skill; native restrictions required for isolation | Same limitation | Same limitation |
| Crew references | Portable JSON plus optional native agent | Portable JSON | Portable JSON | Reference data |
| Lifecycle ticket hint | Optional script in `extras/`, added to user settings | Same script on compatible versions | No adapter claimed | None |
| Git pre-push reminder | Optional Bash script in `extras/` | Same script | Same script | Independent of MCP client |
| Crew status line | Optional Claude JSON adapter in `extras/` | Not supported by this adapter | Not supported by this adapter | None |
| Recurring work | User-requested native scheduler | User-requested native scheduler | Discover native support | Discover native support |

Skill discovery conventions vary by client and version. Every file a skill links to
is inside that skill's own folder, so a skill can be installed as one folder. Copy
the whole folder: an individual `SKILL.md` loses its `references/`. The specialized
skills also tell the agent to read `agent-task-workflow` by name, so install that
skill with them. For manual loading, start with `skills/agent-task-workflow/SKILL.md`
and then the relevant specialized skill.

`skills/agent-task-commands/references/` holds generated copies of the procedures in
`commands/`. Edit the originals, then run `python3 scripts/sync_metadata.py`.

The repository does not install or reconfigure a user's global skills, scheduler,
or tool permissions. Commands do not pin a model. Server-authored model/runtime
preferences remain subject to the user's choice and actual host support.

The installed plugin ships no hooks and no scripts. The optional SessionStart
ticket hint in `extras/session-start/` uses the same `cwd` payload in Claude Code
and compatible Codex versions; you add it to your own hook settings. The
status-line adapter remains Claude-specific.

## Validation level

Repository checks cover manifest structure, skill/frontmatter parsing, local
Markdown links, default endpoint/auth, adapter metadata drift, credential-reference
generation, and shell behavior in temporary repositories. CI targets macOS/Linux.
Native Claude validation and the bundled Codex validator can additionally validate
installed CLI schema compatibility.

This does not certify live OAuth across every client, prove prompt-injection
resistance, or equate Markdown tool lists with native restrictions. Record concrete
client/version and authentication evidence before claiming an end-to-end integration.
