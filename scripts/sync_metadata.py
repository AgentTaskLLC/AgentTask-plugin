#!/usr/bin/env python3
"""Generate the Codex manifest and the command copies inside the commands skill."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "agent-task"
COPIES = "skills/agent-task-commands/references"
# The commands skill sends these two to the agent-task-reporting skill, so it needs no copy.
NOT_COPIED = {"report.md", "standup.md"}


def expected_codex_manifest():
    source = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    result = {key: source[key] for key in (
        "name", "version", "description", "author", "homepage", "repository", "license",
        "keywords",
    )}
    result.update({
        "skills": "./skills/",
        "mcpServers": "./.mcp.json",
        "interface": {
            "displayName": "AgentTask",
            "shortDescription": "Tasks, projects, reports, and crew workflows.",
            "longDescription": source["description"],
            "developerName": source["author"]["name"],
            "category": "Productivity",
            "capabilities": ["Read", "Write"],
            "websiteURL": "https://www.agent-task.com",
            "defaultPrompt": [
                "Start work on an AgentTask ticket.",
                "Summarize project progress and blockers.",
                "Plan today's focus in AgentTask.",
            ],
        },
    })
    return result


def command_copy_problems(plugin):
    expected = {path.name: path.read_bytes() for path in (plugin / "commands").glob("*.md")
                if path.name not in NOT_COPIED}
    actual = {path.name: path.read_bytes() for path in (plugin / COPIES).glob("*")}
    return sorted(name for name in expected.keys() | actual.keys()
                  if expected.get(name) != actual.get(name))


def write_command_copies(plugin):
    for name in command_copy_problems(plugin):
        source, copy = plugin / "commands" / name, plugin / COPIES / name
        if name in NOT_COPIED or not source.exists():
            copy.unlink()
        else:
            copy.parent.mkdir(parents=True, exist_ok=True)
            copy.write_bytes(source.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = PLUGIN / ".codex-plugin/plugin.json"
    expected = json.dumps(expected_codex_manifest(), indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            parser.exit(1, "Codex metadata is stale; run python3 scripts/sync_metadata.py\n")
        problems = command_copy_problems(PLUGIN)
        if problems:
            parser.exit(1, "Command copies in " + COPIES + " are stale (" + ", ".join(problems)
                        + "); run python3 scripts/sync_metadata.py\n")
        print("Adapter metadata and command copies are synchronized.")
    else:
        if path.is_symlink():
            parser.exit(1, "Refusing a symlink manifest.\n")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
        write_command_copies(PLUGIN)
        print("Updated plugins/agent-task/.codex-plugin/plugin.json and " + COPIES)


if __name__ == "__main__":
    main()
