#!/usr/bin/env python3
"""Guard for the GoAI Executive Assistant plugin (PreToolUse hook).

Week 1 is read-only and drafts only. This hook enforces it.

Input : JSON on stdin with tool_name, tool_input, cwd.
Output: exit 0, no output          = allow
        exit 2, message on stderr  = block
        exit 0, JSON on stdout     = ask the executive (permissionDecision "ask")

Python 3.9 compatible. Standard library only. Every internal error fails
closed (block). tool_input is never logged (privacy).
"""
import datetime
import json
import os
import sys

READ_PREFIXES = (
    "get_", "list_", "search_", "read_", "download_", "find_", "fetch",
    "query", "view_", "show_", "describe", "lookup", "who_", "count_",
)
DRAFT_TOOLS = ("create_draft", "update_draft")

MODE_WEEK1 = "week1"
MODE_STANDARD = "standard"

POINTER_REL = os.path.join(".goai-exec-assistant", "workspace.txt")
DEFAULT_WORKSPACE_NAME = "ExecutiveAssistant"


def short_name(tool_name):
    """Part of tool_name after the last '__', lower-case."""
    return str(tool_name).rsplit("__", 1)[-1].strip().lower()


def classify(tool_name):
    """Return 'read', 'draft' or 'write'. Anything unknown is 'write'."""
    name = short_name(tool_name)
    if name in DRAFT_TOOLS:
        return "draft"
    if name.startswith(READ_PREFIXES):
        return "read"
    return "write"


def decide(tool_name, mode):
    """Return 'allow', 'block' or 'ask'."""
    if not isinstance(tool_name, str) or not tool_name.startswith("mcp__"):
        return "allow"
    kind = classify(tool_name)
    if kind in ("read", "draft"):
        return "allow"
    if mode == MODE_STANDARD:
        return "ask"
    return "block"


def find_workspace(env, home):
    """EA_WORKSPACE, else first line of ~/.goai-exec-assistant/workspace.txt,
    else ~/ExecutiveAssistant."""
    value = (env.get("EA_WORKSPACE") or "").strip()
    if value:
        return os.path.expanduser(value)
    pointer = os.path.join(home, POINTER_REL)
    try:
        with open(pointer, "r", encoding="utf-8", errors="replace") as handle:
            first = handle.readline().strip()
        if first:
            return os.path.expanduser(first)
    except (OSError, IOError):
        pass
    return os.path.join(home, DEFAULT_WORKSPACE_NAME)


def read_mode(workspace):
    """Read 'mode:' from <workspace>/CONFIG.md. Fail closed to week1."""
    try:
        path = os.path.join(workspace, "CONFIG.md")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                stripped = line.strip()
                if stripped.lower().startswith("mode:"):
                    value = stripped[5:].strip().lower()
                    if value == MODE_STANDARD:
                        return MODE_STANDARD
                    return MODE_WEEK1
    except Exception:
        return MODE_WEEK1
    return MODE_WEEK1


def read_paused(workspace):
    """True if CONFIG.md has 'paused: true'. Unreadable file = not paused (mode logic still fails closed)."""
    try:
        path = os.path.join(workspace, "CONFIG.md")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                stripped = line.strip().lower()
                if stripped.startswith("paused:"):
                    return stripped[7:].strip() == "true"
    except Exception:
        return False
    return False


def log_action(workspace, verdict, tool_name, mode):
    """Append one line to <workspace>/ACTIONS.log. Best effort, never raises."""
    try:
        if not os.path.isdir(workspace):
            return
        stamp = datetime.datetime.now().replace(microsecond=0).isoformat()
        name = " ".join(str(tool_name).split())[:300]
        line = "%s | guard | %s | %s | mode=%s\n" % (stamp, verdict, name, mode)
        with open(os.path.join(workspace, "ACTIONS.log"), "a", encoding="utf-8") as handle:
            handle.write(line)
    except Exception:
        pass


def block(message):
    sys.stderr.write(message.rstrip() + "\n")
    return 2


def run(stdin_text, env, home):
    """Core logic. Returns (exit_code, stdout_text)."""
    workspace = find_workspace(env, home)
    mode = read_mode(workspace)

    if not stdin_text or not stdin_text.strip():
        log_action(workspace, "BLOCK", "(empty input)", mode)
        return block("Guard blocked this action: no input received. Week 1 is read-only and drafts only."), ""
    try:
        payload = json.loads(stdin_text)
    except ValueError:
        log_action(workspace, "BLOCK", "(bad input)", mode)
        return block("Guard blocked this action: input was not valid JSON. Week 1 is read-only and drafts only."), ""
    tool_name = payload.get("tool_name") if isinstance(payload, dict) else None
    if not isinstance(tool_name, str) or not tool_name:
        log_action(workspace, "BLOCK", "(no tool name)", mode)
        return block("Guard blocked this action: no tool name in input. Week 1 is read-only and drafts only."), ""

    if tool_name.startswith("mcp__") and read_paused(workspace):
        log_action(workspace, "BLOCK", tool_name, mode + ",paused")
        return block(
            "The assistant is paused (the executive said stop). Blocked: %s. "
            "Do nothing until the executive says resume." % tool_name
        ), ""

    verdict = decide(tool_name, mode)
    if verdict == "block":
        log_action(workspace, "BLOCK", tool_name, mode)
        return block(
            "Week 1 is read-only and drafts only. Blocked: %s. "
            "Do not retry or look for a way around this. Add one line to NEEDS-YOU.md "
            "for the executive and carry on with the rest." % tool_name
        ), ""
    if verdict == "ask":
        log_action(workspace, "ASK", tool_name, mode)
        out = {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "ask",
                "permissionDecisionReason": (
                    "This action changes something outside your drafts: %s. "
                    "The assistant asks you every time." % tool_name
                ),
            }
        }
        return 0, json.dumps(out)
    log_action(workspace, "ALLOW", tool_name, mode)
    return 0, ""


def main():
    try:
        try:
            stdin_text = sys.stdin.buffer.read().decode("utf-8", "replace")
        except Exception:
            stdin_text = ""
        home = os.path.expanduser("~")
        code, out = run(stdin_text, os.environ, home)
        if out:
            sys.stdout.write(out)
            sys.stdout.flush()
        return code
    except Exception as exc:  # fail closed
        sys.stderr.write(
            "Guard blocked this action: internal error (%s). "
            "Week 1 is read-only and drafts only.\n" % type(exc).__name__
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
