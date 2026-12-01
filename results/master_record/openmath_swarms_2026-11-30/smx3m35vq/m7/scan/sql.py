#!/usr/bin/env python3
"""Run one or more read-only SQL statements against the LMFDB MCP mirror.

usage: python3 sql.py -f queries.sql        (statements separated by ';' at line ends)
       python3 sql.py "SELECT ..."
Prints {'error': ...} or the rows, compactly.
"""
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcp import rpc

def run(sql):
    r = rpc("tools/call", {"name": "run_sql", "arguments": {"sql": sql}})
    res = r.get("result", r)
    txt = "".join(c.get("text", "") for c in res.get("content", []))
    try:
        return json.loads(txt)
    except Exception:
        return {"raw": txt}

if __name__ == "__main__":
    if sys.argv[1] == "-f":
        stmts = [s.strip() for s in open(sys.argv[2]).read().split(";;") if s.strip()]
    else:
        stmts = [sys.argv[1]]
    for s in stmts:
        print("###", re.sub(r"\s+", " ", s)[:200])
        out = run(s)
        if isinstance(out, dict) and "error" in out:
            print("  ERROR:", out["error"])
        else:
            rows = out.get("rows", out) if isinstance(out, dict) else out
            print("  n=%d" % len(rows) if isinstance(rows, list) else "  " + str(out)[:400])
            for row in (rows[:8] if isinstance(rows, list) else []):
                print("  ", row)
            if isinstance(rows, list) and len(rows) > 8:
                print("   ... (%d more)" % (len(rows) - 8))
