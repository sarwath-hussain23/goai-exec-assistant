"""Tests for plugin/hooks/guard.py.

Run from the product root:
    python3 -m unittest discover -s plugin/tests
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN_ROOT = os.path.dirname(HERE)
GUARD = os.path.join(PLUGIN_ROOT, "hooks", "guard.py")
sys.path.insert(0, os.path.join(PLUGIN_ROOT, "hooks"))

import guard  # noqa: E402

UUID_PREFIX = "mcp__1178a49d-663a-4827-bfc9-4b98fd5b8f47__"

READ_TOOLS = [
    "get_message", "get_thread", "list_events", "list_drafts", "search_threads",
    "search_files", "read_file_content", "download_file_content",
    "download_gmail_attachment", "find_person", "fetch", "query", "view_event",
    "show_today", "describe_calendar", "lookup_contact", "who_am_i",
    "count_messages", "get_draft",
]
DRAFT_TOOLS = ["create_draft", "update_draft"]
WRITE_TOOLS = [
    "send_message", "reply", "forward", "delete_draft", "trash_thread",
    "label_thread", "archive", "share_file", "create_event", "update_event",
    "respond_to_event", "create_file", "update_file",
]


class Env(object):
    """A temporary workspace and home folder."""

    def __init__(self, config_text=None, config_bytes=None):
        self.root = tempfile.mkdtemp(prefix="ea-guard-test-")
        self.home = os.path.join(self.root, "home")
        self.workspace = os.path.join(self.root, "ws")
        os.makedirs(self.home)
        os.makedirs(self.workspace)
        if config_text is not None:
            with open(os.path.join(self.workspace, "CONFIG.md"), "w") as handle:
                handle.write(config_text)
        if config_bytes is not None:
            with open(os.path.join(self.workspace, "CONFIG.md"), "wb") as handle:
                handle.write(config_bytes)

    def cleanup(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def run(self, tool_name, tool_input=None, raw_stdin=None):
        if raw_stdin is None:
            raw_stdin = json.dumps({
                "tool_name": tool_name,
                "tool_input": tool_input if tool_input is not None else {},
                "cwd": self.root,
            })
        env = dict(os.environ)
        env["EA_WORKSPACE"] = self.workspace
        env["HOME"] = self.home
        proc = subprocess.run(
            [sys.executable, GUARD],
            input=raw_stdin.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            timeout=30,
        )
        return proc.returncode, proc.stdout.decode("utf-8"), proc.stderr.decode("utf-8")

    def log(self):
        path = os.path.join(self.workspace, "ACTIONS.log")
        if not os.path.exists(path):
            return ""
        with open(path) as handle:
            return handle.read()


class GuardTestCase(unittest.TestCase):
    def make_env(self, **kwargs):
        env = Env(**kwargs)
        self.addCleanup(env.cleanup)
        return env


class TestClassify(GuardTestCase):
    def test_read_tools(self):
        for name in READ_TOOLS:
            self.assertEqual(guard.classify("mcp__srv__" + name), "read", name)

    def test_draft_tools(self):
        for name in DRAFT_TOOLS:
            self.assertEqual(guard.classify("mcp__srv__" + name), "draft", name)

    def test_write_tools(self):
        for name in WRITE_TOOLS:
            self.assertEqual(guard.classify("mcp__srv__" + name), "write", name)

    def test_unknown_is_write(self):
        self.assertEqual(guard.classify("mcp__srv__frobnicate"), "write")

    def test_case_insensitive(self):
        self.assertEqual(guard.classify("mcp__srv__Get_Thread"), "read")
        self.assertEqual(guard.classify("mcp__srv__Send_Message"), "write")

    def test_long_uuid_prefix(self):
        self.assertEqual(guard.classify(UUID_PREFIX + "get_thread"), "read")
        self.assertEqual(guard.classify(UUID_PREFIX + "create_draft"), "draft")
        self.assertEqual(guard.classify(UUID_PREFIX + "send_message"), "write")

    def test_draft_lookalikes_are_write(self):
        self.assertEqual(guard.classify("mcp__srv__create_draft_and_send"), "write")
        self.assertEqual(guard.classify("mcp__srv__delete_draft"), "write")

    def test_decide(self):
        self.assertEqual(guard.decide("Bash", "week1"), "allow")
        self.assertEqual(guard.decide("mcp__s__get_thread", "week1"), "allow")
        self.assertEqual(guard.decide("mcp__s__send_message", "week1"), "block")
        self.assertEqual(guard.decide("mcp__s__send_message", "standard"), "ask")
        self.assertEqual(guard.decide("mcp__s__send_message", "garbage"), "block")


class TestReadMode(GuardTestCase):
    def test_week1(self):
        env = self.make_env(config_text="mode: week1\npaused: false\n")
        self.assertEqual(guard.read_mode(env.workspace), "week1")

    def test_standard(self):
        env = self.make_env(config_text="mode: week1\n")
        with open(os.path.join(env.workspace, "CONFIG.md"), "w") as handle:
            handle.write("week1_start: 2026-12-07\nmode: standard\n")
        self.assertEqual(guard.read_mode(env.workspace), "standard")

    def test_missing_file(self):
        env = self.make_env()
        self.assertEqual(guard.read_mode(env.workspace), "week1")

    def test_missing_folder(self):
        self.assertEqual(guard.read_mode("/nonexistent/folder/for/test"), "week1")

    def test_garbage_value(self):
        env = self.make_env(config_text="mode: banana\n")
        self.assertEqual(guard.read_mode(env.workspace), "week1")

    def test_empty_value(self):
        env = self.make_env(config_text="mode:\n")
        self.assertEqual(guard.read_mode(env.workspace), "week1")

    def test_no_mode_line(self):
        env = self.make_env(config_text="paused: false\n")
        self.assertEqual(guard.read_mode(env.workspace), "week1")

    def test_unreadable_bytes(self):
        env = self.make_env(config_bytes=b"\xff\xfe\x00garbage")
        self.assertEqual(guard.read_mode(env.workspace), "week1")


class TestFindWorkspace(GuardTestCase):
    def test_env_wins(self):
        self.assertEqual(guard.find_workspace({"EA_WORKSPACE": "/x/y"}, "/h"), "/x/y")

    def test_pointer_file(self):
        env = self.make_env()
        pointer_dir = os.path.join(env.home, ".goai-exec-assistant")
        os.makedirs(pointer_dir)
        with open(os.path.join(pointer_dir, "workspace.txt"), "w") as handle:
            handle.write("/some/place\nsecond line\n")
        self.assertEqual(guard.find_workspace({}, env.home), "/some/place")

    def test_default(self):
        env = self.make_env()
        self.assertEqual(
            guard.find_workspace({}, env.home),
            os.path.join(env.home, "ExecutiveAssistant"),
        )

    def test_empty_env_falls_through(self):
        env = self.make_env()
        self.assertEqual(
            guard.find_workspace({"EA_WORKSPACE": "  "}, env.home),
            os.path.join(env.home, "ExecutiveAssistant"),
        )


class TestGuardProcess(GuardTestCase):
    def assert_blocked(self, result, tool):
        code, out, err = result
        self.assertEqual(code, 2, "%s should be blocked" % tool)
        self.assertEqual(out, "")
        self.assertIn("Week 1 is read-only and drafts only", err)
        self.assertIn(tool, err)

    def assert_allowed(self, result, tool):
        code, out, err = result
        self.assertEqual(code, 0, "%s should be allowed: %s" % (tool, err))
        self.assertEqual(out, "")

    def test_read_allowed_both_modes(self):
        for mode in ("week1", "standard"):
            env = self.make_env(config_text="mode: %s\n" % mode)
            for name in READ_TOOLS:
                tool = "mcp__srv__" + name
                self.assert_allowed(env.run(tool), tool)

    def test_drafts_allowed_both_modes(self):
        for mode in ("week1", "standard"):
            env = self.make_env(config_text="mode: %s\n" % mode)
            for name in DRAFT_TOOLS:
                tool = "mcp__srv__" + name
                self.assert_allowed(env.run(tool), tool)

    def test_write_blocked_in_week1(self):
        env = self.make_env(config_text="mode: week1\n")
        for name in WRITE_TOOLS:
            tool = "mcp__srv__" + name
            self.assert_blocked(env.run(tool), tool)

    def test_write_asks_in_standard(self):
        env = self.make_env(config_text="mode: standard\n")
        for name in WRITE_TOOLS:
            tool = "mcp__srv__" + name
            code, out, err = env.run(tool)
            self.assertEqual(code, 0, tool)
            data = json.loads(out)
            hso = data["hookSpecificOutput"]
            self.assertEqual(hso["hookEventName"], "PreToolUse")
            self.assertEqual(hso["permissionDecision"], "ask")
            self.assertTrue(hso["permissionDecisionReason"])

    def test_missing_config_is_week1(self):
        env = self.make_env()
        self.assert_blocked(env.run("mcp__srv__send_message"), "mcp__srv__send_message")
        self.assert_allowed(env.run("mcp__srv__get_thread"), "mcp__srv__get_thread")

    def test_garbage_mode_is_week1(self):
        env = self.make_env(config_text="mode: yolo\n")
        self.assert_blocked(env.run("mcp__srv__send_message"), "mcp__srv__send_message")

    def test_empty_stdin_blocked(self):
        env = self.make_env(config_text="mode: standard\n")
        code, out, err = env.run(None, raw_stdin="")
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertTrue(err.strip())

    def test_whitespace_stdin_blocked(self):
        env = self.make_env()
        code, out, err = env.run(None, raw_stdin="   \n")
        self.assertEqual(code, 2)

    def test_bad_json_blocked(self):
        env = self.make_env()
        code, out, err = env.run(None, raw_stdin="{not json")
        self.assertEqual(code, 2)
        self.assertTrue(err.strip())

    def test_json_without_tool_name_blocked(self):
        env = self.make_env()
        code, out, err = env.run(None, raw_stdin=json.dumps({"tool_input": {}}))
        self.assertEqual(code, 2)

    def test_json_not_object_blocked(self):
        env = self.make_env()
        code, out, err = env.run(None, raw_stdin="[1, 2]")
        self.assertEqual(code, 2)

    def test_long_uuid_prefix(self):
        env = self.make_env(config_text="mode: week1\n")
        self.assert_allowed(env.run(UUID_PREFIX + "get_thread"), "get_thread")
        self.assert_allowed(env.run(UUID_PREFIX + "create_draft"), "create_draft")
        self.assert_blocked(env.run(UUID_PREFIX + "send_message"), UUID_PREFIX + "send_message")
        std = self.make_env(config_text="mode: standard\n")
        code, out, err = std.run(UUID_PREFIX + "send_message")
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "ask")

    def test_non_mcp_tool_allowed(self):
        env = self.make_env(config_text="mode: week1\n")
        for tool in ("Bash", "Write", "Edit", "Read"):
            self.assert_allowed(env.run(tool), tool)

    def test_actions_log_line(self):
        env = self.make_env(config_text="mode: week1\n")
        env.run("mcp__srv__send_message", {"to": "someone@example.com", "body": "SECRET-BODY"})
        env.run("mcp__srv__get_thread", {"id": "SECRET-ID"})
        std = self.make_env(config_text="mode: standard\n")
        std.run("mcp__srv__send_message", {"body": "SECRET-BODY"})
        lines = env.log().strip().splitlines()
        self.assertEqual(len(lines), 2)
        self.assertRegex(
            lines[0],
            r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2} \| guard \| BLOCK \| mcp__srv__send_message \| mode=week1$",
        )
        self.assertRegex(
            lines[1],
            r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2} \| guard \| ALLOW \| mcp__srv__get_thread \| mode=week1$",
        )
        std_lines = std.log().strip().splitlines()
        self.assertEqual(len(std_lines), 1)
        self.assertIn("| guard | ASK | mcp__srv__send_message | mode=standard", std_lines[0])

    def test_tool_input_never_logged(self):
        env = self.make_env(config_text="mode: week1\n")
        env.run("mcp__srv__send_message", {"to": "x@example.com", "body": "SECRET-BODY"})
        env.run("mcp__srv__create_draft", {"body": "SECRET-DRAFT"})
        text = env.log()
        self.assertTrue(text)
        for secret in ("SECRET-BODY", "SECRET-DRAFT", "x@example.com"):
            self.assertNotIn(secret, text)

    def test_missing_workspace_does_not_crash(self):
        env = self.make_env()
        shutil.rmtree(env.workspace)
        code, out, err = env.run("mcp__srv__get_thread")
        self.assertEqual(code, 0)
        code, out, err = env.run("mcp__srv__send_message")
        self.assertEqual(code, 2)
        self.assertFalse(os.path.exists(env.workspace))

    def test_log_failure_does_not_fail_hook(self):
        env = self.make_env(config_text="mode: week1\n")
        os.makedirs(os.path.join(env.workspace, "ACTIONS.log"))  # a folder: append fails
        self.assert_allowed(env.run("mcp__srv__get_thread"), "get_thread")
        self.assert_blocked(env.run("mcp__srv__send_message"), "mcp__srv__send_message")

    def test_pointer_file_used_when_no_env(self):
        env = self.make_env(config_text="mode: standard\n")
        pointer_dir = os.path.join(env.home, ".goai-exec-assistant")
        os.makedirs(pointer_dir)
        with open(os.path.join(pointer_dir, "workspace.txt"), "w") as handle:
            handle.write(env.workspace + "\n")
        run_env = dict(os.environ)
        run_env.pop("EA_WORKSPACE", None)
        run_env["HOME"] = env.home
        proc = subprocess.run(
            [sys.executable, GUARD],
            input=json.dumps({"tool_name": "mcp__srv__send_message"}).encode(),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=run_env, timeout=30,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(
            json.loads(proc.stdout.decode())["hookSpecificOutput"]["permissionDecision"], "ask"
        )


class TestHooksJson(unittest.TestCase):
    def test_registration(self):
        with open(os.path.join(PLUGIN_ROOT, "hooks", "hooks.json")) as handle:
            data = json.load(handle)
        entries = data["hooks"]["PreToolUse"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["matcher"], "mcp__.*")
        hook = entries[0]["hooks"][0]
        self.assertEqual(hook["type"], "command")
        self.assertEqual(hook["command"], 'python3 "${CLAUDE_PLUGIN_ROOT}/hooks/guard.py"')


class PausedTests(unittest.TestCase):
    """paused: true blocks every connector call in both modes (the stop skill sets it)."""

    def run_case(self, mode, tool):
        env = Env(config_text="mode: %s\npaused: true\n" % mode)
        self.addCleanup(env.cleanup)
        return env.run(UUID_PREFIX + tool), env

    def test_read_blocked_when_paused(self):
        for mode in ("week1", "standard"):
            (code, out, err), env = self.run_case(mode, "search_threads")
            self.assertEqual(code, 2)
            self.assertIn("paused", err.lower())
            self.assertIn("paused", env.log())

    def test_draft_blocked_when_paused(self):
        for mode in ("week1", "standard"):
            (code, out, err), _ = self.run_case(mode, "create_draft")
            self.assertEqual(code, 2)

    def test_not_paused_when_false(self):
        env = Env(config_text="mode: week1\npaused: false\n")
        self.addCleanup(env.cleanup)
        code, out, err = env.run(UUID_PREFIX + "search_threads")
        self.assertEqual(code, 0)

    def test_non_mcp_tool_not_blocked_when_paused(self):
        env = Env(config_text="mode: week1\npaused: true\n")
        self.addCleanup(env.cleanup)
        code, out, err = env.run("Read")
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
