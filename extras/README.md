# Optional local helpers

These scripts are **not** part of the installed AgentTask plugin. The plugin ships
only instructions, commands, skills, and its MCP connection, so installing it runs
nothing on your computer. Copy what you want from this folder and install it
yourself. All three need Bash and Git 2.31+ on macOS or Linux; the status line and
session hint also need jq.

## Git pre-push crew reminder

Run the installer from the repository you want to protect:

```sh
bash /path/to/extras/git-hooks/install-crew-hooks.sh status
bash /path/to/extras/git-hooks/install-crew-hooks.sh install
bash /path/to/extras/git-hooks/install-crew-hooks.sh uninstall
```

Installation is opt-in. `--blocking` requires acknowledgment before a push when
synced crews exist; otherwise the hook only reminds. `--force` replaces a foreign
hook and backs it up; `--no-backup` suppresses that backup and requires `--force`.
Status and uninstall preserve foreign hooks. The installer honors `core.hooksPath`
and stays silent in repositories without synced crews.

The hook checks portable references and Claude crew files. It does not run crews
or prove a review happened. `AGENT_TASK_HOOK_ACK=1` acknowledges blocking mode;
`AGENT_TASK_HOOK_SILENT=true` suppresses messages without changing the decision.

## Claude crew status line

`statusline/crew-statusline.sh` reads Claude's JSON payload and uses
`workspace.current_dir` (then `cwd`) to find synced Claude crews. Point your user
settings' `statusLine` command at a stable absolute path to the script. Missing jq,
invalid input, or no crews produces no status text.

## SessionStart branch ticket hint

`session-start/session-start.sh` reads the session's `cwd`, takes a ticket code such
as `AI-123` from the current Git branch name, and prints a one-line hint. It never
calls the network, edits files, or changes the board. To use it, add a
`SessionStart` command hook to your own Claude Code settings that runs
`bash /absolute/path/to/session-start.sh`.
