#!/usr/bin/env python3
"""Create a lightweight SVG snapshot from the account's public GitHub events."""
import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_USERNAME", "phcostat")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT = "assets/activity.svg"

def fetch_events():
    url = f"https://api.github.com/users/{USERNAME}/events/public?per_page=100"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "phcostat-profile-readme"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)

def esc(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def main():
    try:
        events = fetch_events()
        recent = events[:5]
        rows = []
        for event in recent:
            repo = event.get("repo", {}).get("name", "unknown repository").split("/")[-1]
            kind = event.get("type", "Activity").replace("Event", "")
            when = event.get("created_at", "")[:10]
            rows.append((kind, repo, when))

        lines = [
            '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="210" viewBox="0 0 1000 210">',
            '<rect width="1000" height="210" rx="16" fill="#101e2d"/>',
            '<text x="28" y="35" fill="#e7d5b6" font-family="Arial" font-size="11" letter-spacing="3">LIVE FIELD NOTES / PUBLIC GITHUB ACTIVITY</text>',
        ]
        if rows:
            for i, (kind, repo, when) in enumerate(rows):
                y = 72 + i * 25
                lines.append(f'<text x="30" y="{y}" fill="#d9bd91" font-family="Arial" font-size="11">{esc(when)}</text>')
                lines.append(f'<text x="145" y="{y}" fill="#eef2f4" font-family="Arial" font-size="12">{esc(kind)} · {esc(repo)}</text>')
            lines.append('<text x="30" y="195" fill="#8498a5" font-family="Arial" font-size="9">Based on recent public events · refreshed daily</text>')
        else:
            lines += [
                '<text x="30" y="92" fill="#eef2f4" font-family="Georgia" font-size="24">A quiet moment in the logbook.</text>',
                '<text x="30" y="122" fill="#9aabb5" font-family="Arial" font-size="12">No recent public events were returned by the GitHub API.</text>',
            ]
        lines.append('</svg>')
        os.makedirs("assets", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as file:
            file.write("\n".join(lines))
        print(f"Updated {OUT} at {datetime.now(timezone.utc).isoformat()}")
    except Exception as exc:
        # Keep the committed fallback SVG if the public API is temporarily unavailable.
        print(f"Activity update skipped: {exc}")

if __name__ == "__main__":
    main()
