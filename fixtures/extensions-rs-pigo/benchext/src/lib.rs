// SPDX-License-Identifier: MIT

// Package benchext is the Rust SDK port of bench-ext-NN.ts, the ten identical trivial extensions of the Buffon overhead bench: a tool, a command and
// four event handlers. The port is behaviour-equivalent to the TypeScript original (same tool result, same command, same handler set).
use std::sync::Arc;
use std::sync::atomic::{AtomicU64, Ordering};

use pig_sdk::{CommandResult, Extension, ToolResult};
use serde_json::json;

/// New returns extension bench-ext-<nn> with tool bench_tool_<nn>, command bench-<nn> and handlers for session_start, before_agent_start, tool_call and
/// turn_end that count their events. The tool reports the count in its details, as the TypeScript original does.
pub fn new(nn: &'static str) -> Extension {
    let events = Arc::new(AtomicU64::new(0));
    let mut ext = Extension::new(format!("bench-ext-{nn}"));
    let tool_events = Arc::clone(&events);
    ext.tool(
        format!("bench_tool_{nn}"),
        "Return a fixed string. Used by the overhead bench only.",
        json!({"type": "object", "properties": {"value": {"type": "string"}}, "additionalProperties": false}),
        move |_ctx, _params: serde_json::Value| {
            ToolResult::Json(json!({
                "content": format!("bench {nn} ok"),
                "details": {"events": tool_events.load(Ordering::SeqCst)},
            }))
        },
    );
    ext.command(format!("bench-{nn}"), format!("Bench command {nn}"), |_ctx, _args| CommandResult::Ok);
    for name in ["session_start", "tool_call", "turn_end"] {
        let handler_events = Arc::clone(&events);
        ext.on_event(name, move |_ctx, _data| {
            handler_events.fetch_add(1, Ordering::SeqCst);
            None
        });
    }
    let before_events = Arc::clone(&events);
    ext.on_before_agent_start(move |_ctx, _event| {
        before_events.fetch_add(1, Ordering::SeqCst);
        Ok(None)
    });
    ext
}
