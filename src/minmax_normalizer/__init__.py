from __future__ import annotations

def solve(rows):
    if not rows or not rows[0] or any(len(r)!=len(rows[0]) for r in rows): raise ValueError("rectangular data required")
    lo=[min(r[j] for r in rows) for j in range(len(rows[0]))]; hi=[max(r[j] for r in rows) for j in range(len(rows[0]))]
    return [[0.0 if hi[j]==lo[j] else (r[j]-lo[j])/(hi[j]-lo[j]) for j in range(len(lo))] for r in rows]
