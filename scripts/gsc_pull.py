#!/usr/bin/env python3
"""Pull Search Console data for wakeup-your-friend.club via SA impersonation."""
import json, subprocess, sys, urllib.parse, urllib.request
from datetime import date, timedelta

SA = "kenosis-seo@project-2e64a26d-5141-4a7f-917.iam.gserviceaccount.com"
PROP = "sc-domain:wakeup-your-friend.club"
SCOPES = "https://www.googleapis.com/auth/webmasters.readonly"
GCLOUD = "/home/ante/google-cloud-sdk/bin/gcloud"

def token():
    return subprocess.run(
        [GCLOUD, "auth", "print-access-token", "--impersonate-service-account=" + SA,
         "--scopes=" + SCOPES],
        capture_output=True, text=True, check=True).stdout.strip()

def query(tok, body):
    url = ("https://www.googleapis.com/webmasters/v3/sites/" +
           urllib.parse.quote(PROP, safe="") + "/searchAnalytics/query")
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + tok,
                                          "Content-Type": "application/json"})
    rows, start = [], 0
    while True:
        body["startRow"] = start
        with urllib.request.urlopen(req) as r:
            data = json.load(r)
        batch = data.get("rows", [])
        rows.extend(batch)
        if len(batch) < body.get("rowLimit", 25000):
            break
        start += len(batch)
    return rows

def main():
    import urllib.parse
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    end = date.today() - timedelta(days=2)  # GSC lags ~2 days
    start = end - timedelta(days=days)
    base = {"startDate": start.isoformat(), "endDate": end.isoformat(), "rowLimit": 25000}
    tok = token()

    q = query(tok, dict(base, dimensions=["query"]))
    p = query(tok, dict(base, dimensions=["page"]))
    d = query(tok, dict(base, dimensions=["date"]))

    def fmt(rows, dim):
        return [{"key": r["keys"][0], "clicks": r["clicks"], "imp": r["impressions"],
                 "ctr": round(r["ctr"] * 100, 1), "pos": round(r["position"], 1)} for r in rows]

    out = {"range": [start.isoformat(), end.isoformat()],
           "queries": fmt(q, "q"), "pages": fmt(p, "page"), "dates": fmt(d, "d")}
    import os
    os.makedirs("scripts/gsc", exist_ok=True)
    snap = "scripts/gsc/" + date.today().isoformat() + ".json"
    json.dump(out, open(snap, "w"), indent=1)
    json.dump(out, open("scripts/gsc_data.json", "w"), indent=1)
    print(f"snapshot: {snap}\n")

    tot_c = sum(r["clicks"] for r in q)
    tot_i = sum(r["impressions"] for r in q)
    print(f"{start} .. {end}: {len(q)} queries, {tot_c} clicks, {tot_i} impressions\n")
    print("-- Striking distance (pos 4-20, sorted by impressions) --")
    sd = [r for r in out["queries"] if 4 <= r["pos"] <= 20]
    for r in sorted(sd, key=lambda x: -x["imp"])[:25]:
        print(f'{r["imp"]:4d} imp  pos {r["pos"]:5.1f}  {r["clicks"]} clk  {r["key"]}')
    print("\n-- Pages --")
    for r in sorted(out["pages"], key=lambda x: -x["imp"])[:12]:
        print(f'{r["imp"]:4d} imp  pos {r["pos"]:5.1f}  {r["clicks"]} clk  {r["key"]}')
    print("\n-- Weekly trend --")
    weeks = {}
    for r in out["dates"]:
        wk = r["key"][:8] + str(int(r["key"][8:10]) // 7)
        w = weeks.setdefault(wk, [0, 0])
        w[0] += r["clicks"]; w[1] += r["imp"]
    for wk in sorted(weeks):
        c, i = weeks[wk]
        print(f"{wk}: {c} clicks, {i} impressions")

if __name__ == "__main__":
    main()
