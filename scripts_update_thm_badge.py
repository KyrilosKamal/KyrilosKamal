#!/usr/bin/env python3
"""Refresh assets/thm_badge.svg from TryHackMe public API; falls back to assets/thm-stats.json.
Run from a residential connection (TryHackMe blocks datacenter IPs)."""
import json,urllib.request,pathlib
root=pathlib.Path(__file__).parent
try:
 req=urllib.request.Request("https://tryhackme.com/api/v2/public-profile?username=Hackth3Path",headers={"User-Agent":"Mozilla/5.0"})
 d=json.load(urllib.request.urlopen(req,timeout=15))["data"]
 s={"top":f"Top {d['topPercentage']}%","level":str(d.get("level","")),"rooms":d["completedRoomsNumber"],"badges":d["badgesNumber"],"streak":d["largestStreak"],"league":str(d.get("leagueTier","")).title()}
except Exception as e:
 print("API unavailable, keeping last verified stats:",e); s=json.load(open(root/"assets/thm-stats.json"))
cells=[("RANK",s["top"]),("LEVEL",s["level"]),("ROOMS",s["rooms"]),("BADGES",s["badges"]),("BEST STREAK",f"{s['streak']} days"),("LEAGUE",s["league"])]
w=720;cw=w//3;p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="170" viewBox="0 0 {w} 170" font-family="Segoe UI,Arial,sans-serif"><rect width="{w}" height="170" rx="14" fill="#0d1117"/><rect width="{w}" height="170" rx="14" fill="none" stroke="#1f6feb" stroke-width="2"/><text x="24" y="38" fill="#58a6ff" font-size="20" font-weight="700">TryHackMe \u00b7 Hackth3Path</text>']
for i,(k,v) in enumerate(cells):
 x=24+(i%3)*cw;y=78+(i//3)*52;p.append(f'<text x="{x}" y="{y}" fill="#8b949e" font-size="11">{k}</text><text x="{x}" y="{y+24}" fill="#e6edf3" font-size="20" font-weight="600">{v}</text>')
p.append("</svg>");open(root/"assets/thm_badge.svg","w").write("".join(p));print("badge updated")
