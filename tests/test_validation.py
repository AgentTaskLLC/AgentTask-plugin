import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import sync_metadata
import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.doc = self.root / "guide.md"

    def test_duplicate_tool_permissions_in_frontmatter_are_rejected(self):
        self.doc.write_text("---\ndescription: Test\ntools: Read\ntools: Bash\n---\n")
        with self.assertRaisesRegex(ValueError, "duplicate YAML key: tools"):
            validate.frontmatter(self.doc)

    def test_duplicate_json_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            json.loads('{"url": "trusted", "url": "other"}',
                       object_pairs_hook=validate.no_duplicate_keys)

    def test_markdown_parser_ignores_examples_but_checks_real_links(self):
        self.doc.write_text("# Guide\n\n`[example](missing.md)`\n\n"
                            "```md\n[example](missing.md)\n```\n\n[local](#guide)\n")
        with patch.object(validate, "ROOT", self.root):
            validate.check_links(self.doc)
            self.doc.write_text("[missing](missing.md)")
            with self.assertRaisesRegex(ValueError, "broken local link"):
                validate.check_links(self.doc)

    def command(self, name):
        return Path("plugins/agent-task/commands") / name

    def test_allowed_tools_accept_only_plain_read_tools(self):
        validate.check_allowed_tools(self.command("plan.md"), None)
        validate.check_allowed_tools(self.command("plan.md"), "Read, Grep, Glob, LS")
        for value in ("Bash", "Task", "Read(//etc/passwd)", "Read(${HOME}/x)",
                      validate.PREFIX + "fetch", "WebFetch(domain:example.com)", "*"):
            with self.assertRaisesRegex(ValueError, "may list only Read, Grep, Glob, LS"):
                validate.check_allowed_tools(self.command("plan.md"), "Read, " + value)
        with self.assertRaisesRegex(ValueError, "empty entry"):
            validate.check_allowed_tools(self.command("plan.md"), "Read, , Grep")

    def test_plugin_folder_rejects_hooks_and_scripts(self):
        plugin = self.root / "plugin"
        (plugin / ".claude-plugin").mkdir(parents=True)
        (plugin / ".claude-plugin/plugin.json").write_text('{"name": "agent-task"}')
        (plugin / "README.md").write_text("# Plugin\n")
        with patch.object(validate, "PLUGIN", plugin):
            validate.check_local_code()
            for name, content in (("run.sh", "echo hi\n"), ("pre-push", "echo hi\n"),
                                  ("notes.md", "#!/bin/sh\necho hi\n")):
                target = plugin / name
                target.write_text(content)
                with self.assertRaises(ValueError):
                    validate.check_local_code()
                target.unlink()
            (plugin / "hooks").mkdir()
            (plugin / "hooks/hooks.json").write_text('{"hooks": {}}')
            with self.assertRaisesRegex(ValueError, "must not ship hooks"):
                validate.check_local_code()

    def test_skills_must_be_complete_inside_their_folder(self):
        (self.root / "commands").mkdir()
        (self.root / "commands/start.md").write_text("# Start\n")
        (self.root / "commands/report.md").write_text("# Report\n")
        folder = self.root / "skills/agent-task-commands"
        folder.mkdir(parents=True)
        skill = folder / "SKILL.md"
        copy = folder / "references/start.md"
        skill.write_text("[Start](references/start.md) and `references/start.md`\n")
        with patch.object(validate, "PLUGIN", self.root):
            sync_metadata.write_command_copies(self.root)
            self.assertEqual([copy], list((folder / "references").iterdir()))
            validate.check_skill_folders()
            for text in ("[Start](../../commands/start.md)", "See `commands/start.md`.",
                         "[Start](references/missing.md)"):
                with self.subTest(text=text):
                    skill.write_text(text)
                    with self.assertRaisesRegex(ValueError, "outside the skill folder"):
                        validate.check_skill_folders()
            skill.write_text("[Start](references/start.md)\n")
            (self.root / "commands/start.md").write_text("# Start, edited\n")
            with self.assertRaisesRegex(ValueError, "copies differ from commands/: start.md"):
                validate.check_skill_folders()
            sync_metadata.write_command_copies(self.root)
            (folder / "references/old.md").write_text("# Old\n")
            with self.assertRaisesRegex(ValueError, "copies differ from commands/: old.md"):
                validate.check_skill_folders()
            sync_metadata.write_command_copies(self.root)
            validate.check_skill_folders()

    def test_missing_heading_and_escape_are_rejected(self):
        with patch.object(validate, "ROOT", self.root):
            self.doc.write_text("# Guide\n\n[missing](#missing)\n")
            with self.assertRaisesRegex(ValueError, "missing heading"):
                validate.check_links(self.doc)
            self.doc.write_text("[escape](../outside.md)")
            with self.assertRaisesRegex(ValueError, "broken local link"):
                validate.check_links(self.doc)
