#!/usr/bin/env python3
"""Minimal LMFDB MCP client (JSON-RPC over Streamable HTTP, no auth).
usage:  python3 mcp.py --list
        python3 mcp.py <tool> '<json-args>'
        python3 mcp.py --sql < file.sql          (or SQL on stdin)"""
import json, sys, urllib.request

URL = "https://mcp.lmfdb.org/mcp"
HDR = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": "atlas-audit", "version": "1"}}}

def _post(payload):
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers=HDR, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode()
    for line in raw.splitlines():
        if line.startswith("data: "):
            m = json.loads(line[6:])
            if "result" in m or "error" in m:
                return m
    raise RuntimeError("no json-rpc reply: %r" % raw[:400])

def text(m):
    if "error" in m:
        return "ERROR " + json.dumps(m["error"])
    r = m["result"]
    if isinstance(r, dict) and "content" in r:
        return "\n".join(c.get("text", "") for c in r["content"] if c.get("type") == "text")
    return json.dumps(r, indent=1)

def call(tool, args):
    _post(INIT)
    return text(_post({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                       "params": {"name": tool, "arguments": args}}))

if __name__ == "__main__":
    if sys.argv[1] == "--list":
        _post(INIT)
        for t in _post({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})["result"]["tools"]:
            print(t["name"], "::", t.get("description", "")[:100].replace("\n", " "))
    elif sys.argv[1] == "--sql":
        print(call("run_sql", {"sql": sys.stdin.read().strip()}))
    else:
        print(call(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}))
