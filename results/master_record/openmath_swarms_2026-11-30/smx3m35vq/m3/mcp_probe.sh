#!/bin/bash
# minimal Streamable-HTTP MCP client: initialize, keep session id, then call a tool
URL=https://mcp.lmfdb.org/mcp
H=(-H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream')
INIT='{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"audit","version":"0"}}}'
rm -f hdr.txt body.txt
curl -sS -m 30 -D hdr.txt "${H[@]}" -X POST "$URL" -d "$INIT" -o body.txt
echo "== init status/headers =="; grep -i -E '^HTTP|mcp-session-id|content-type' hdr.txt
echo "== init body =="; head -c 1200 body.txt; echo
