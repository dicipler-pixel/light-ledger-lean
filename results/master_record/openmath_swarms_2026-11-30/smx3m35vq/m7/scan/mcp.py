#!/usr/bin/env python3
"""Minimal MCP (Streamable HTTP) client for https://mcp.lmfdb.org/mcp.

The lmfdb-query skill's route is the LMFDB MCP endpoint, but this agent holds no
mcp_connect tool, so we speak JSON-RPC over HTTP directly.

usage:  python3 mcp.py tools
        python3 mcp.py call <tool> '<json-args>'
"""
import sys, json, urllib.request, urllib.error

URL = "https://mcp.lmfdb.org/mcp"

def rpc(method, params):
    body = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json, text/event-stream")
    try:
        raw = urllib.request.urlopen(req, timeout=180).read().decode()
    except urllib.error.HTTPError as e:
        raise SystemExit("HTTP %s: %s" % (e.code, e.read().decode()[:500]))
    if raw.lstrip().startswith("event:") or raw.lstrip().startswith("data:"):
        for line in raw.splitlines():
            if line.startswith("data:"):
                return json.loads(line[5:].strip())
        raise SystemExit("no data line in SSE: " + raw[:300])
    return json.loads(raw)

def main():
    if sys.argv[1] == "tools":
        r = rpc("tools/list", {})
        for t in r["result"]["tools"]:
            print(t["name"], "-", (t.get("description") or "").splitlines()[0][:110])
        return
    if sys.argv[1] == "call":
        name = sys.argv[2]
        args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        r = rpc("tools/call", {"name": name, "arguments": args})
        res = r.get("result", r)
        if res.get("isError"):
            print("TOOL ERROR")
        for c in res.get("content", []):
            print(c.get("text", json.dumps(c)))
        return
    raise SystemExit(__doc__)

if __name__ == "__main__":
    main()
