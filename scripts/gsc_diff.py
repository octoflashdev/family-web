#!/usr/bin/env python3
"""Diff the two most recent GSC snapshots (or two explicit files)."""
import glob, json, sys

def load(f):
    return json.load(open(f))

def queries(snap):
    return {r["key"]: r for r in snap["queries"]}

def main():
    if len(sys.argv) == 3:
        old_f, new_f = sys.argv[1], sys.argv[2]
    else:
        files = sorted(glob.glob("scripts/gsc/*.json"))
        if len(files) < 2:
            print("Need at least two snapshots in scripts/gsc/. Run scripts/gsc_pull.py again later.")
            return
        old_f, new_f = files[-2], files[-1]
    old, new = load(old_f), load(new_f)
    print(f"comparing {old_f} ({old['range'][0]}..{old['range'][1]}) -> {new_f} ({new['range'][0]}..{new['range'][1]})\n")
    o, n = queries(old), queries(new)
    rows = []
    for q in set(o) | set(n):
        a, b = o.get(q), n.get(q)
        rows.append({
            "q": q,
            "imp": b["imp"] if b else 0,
            "pos_old": a["pos"] if a else None,
            "pos_new": b["pos"] if b else None,
            "dpos": (b["pos"] - a["pos"]) if a and b else None,
            "dclk": (b["clicks"] - a["clicks"]) if a and b else None,
        })
    gained = [r for r in rows if r["dpos"] is not None and r["dpos"] <= -1]
    lost = [r for r in rows if r["dpos"] is not None and r["dpos"] >= 1]
    newq = [r for r in rows if r["pos_old"] is None]

    print("-- Improved (position, lower is better) --")
    for r in sorted(gained, key=lambda x: x["dpos"])[:10]:
        print(f'{r["q"]}: {r["pos_old"]:.1f} -> {r["pos_new"]:.1f} ({r["dpos"]:+.1f}), {r["imp"]} imp')
    print("\n-- Dropped --")
    for r in sorted(lost, key=lambda x: -x["dpos"])[:10]:
        print(f'{r["q"]}: {r["pos_old"]:.1f} -> {r["pos_new"]:.1f} ({r["dpos"]:+.1f}), {r["imp"]} imp')
    print("\n-- New queries --")
    for r in sorted(newq, key=lambda x: -x["imp"])[:10]:
        print(f'{r["q"]}: {r["imp"]} imp at {r["pos_new"]:.1f}')
    tc_old = sum(r["clicks"] for r in old["queries"]); tc_new = sum(r["clicks"] for r in new["queries"])
    ti_old = sum(r["imp"] for r in old["queries"]); ti_new = sum(r["imp"] for r in new["queries"])
    print(f"\ntotals: clicks {tc_old} -> {tc_new} ({tc_new - tc_old:+d}), impressions {ti_old} -> {ti_new} ({ti_new - ti_old:+d})")

if __name__ == "__main__":
    main()
