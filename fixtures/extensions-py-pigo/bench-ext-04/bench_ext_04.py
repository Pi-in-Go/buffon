# SPDX-License-Identifier: MIT
# One of ten identical, trivial extensions for the Buffon overhead bench: a tool, a command and four event handlers.
# Python SDK port of bench-ext-04.ts: same registrations, handlers, tool and replies. PiG supplies the staged SDK on PYTHONPATH.
from __future__ import annotations

import pig_sdk


def new_extension() -> pig_sdk.Extension:
    ext = pig_sdk.Extension("bench-ext-04")
    events = {"count": 0}

    def execute(_ctx, _args):
        return {"content": "bench 04 ok", "details": {"events": events["count"]}}

    ext.tool(
        "bench_tool_04",
        "Return a fixed string. Used by the overhead bench only.",
        {"type": "object", "properties": {"value": {"type": "string"}}, "additionalProperties": False},
        execute,
    )
    ext.command("bench-04", "Bench command 04", lambda _ctx, _args: None)

    def count(_ctx, _data):
        events["count"] += 1
        return None

    for name in ("session_start", "before_agent_start", "tool_call", "turn_end"):
        ext.on_event(name, count)
    return ext
