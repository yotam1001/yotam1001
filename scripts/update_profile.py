"""Refresh data/profile.json from the GitHub API, then the matching README text.

Run scripts/gen_assets.py afterwards to redraw the images. To feature another
pull request, add it to "prs" in data/profile.json with "state": "open".
A pull request closed without merging is hidden from the profile.
Any failed request stops the script before it writes anything.
"""
import json
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "profile.json"
README = ROOT / "README.md"
TIDE = "yotam1001/tide-music"


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"https://api.github.com/{path}", headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def tide_numbers():
    releases, page = [], 1
    while batch := api(f"repos/{TIDE}/releases?per_page=100&page={page}"):
        releases += batch
        page += 1
    releases = [r for r in releases if not r["draft"]]
    if not releases:
        raise SystemExit("GitHub returned no Tide releases; keeping the current numbers")
    downloads = sum(a["download_count"] for r in releases for a in r["assets"])
    return {
        "stars": api(f"repos/{TIDE}")["stargazers_count"],
        "releases": len(releases),
        "downloads": downloads // 100 * 100,
    }


def pr_state(pr):
    live = api(f"repos/{pr['repo']}/pulls/{pr['number']}")
    return "merged" if live["merged"] else live["state"]


def replace_once(pattern, new, text):
    text, count = re.subn(pattern, lambda _: new, text, flags=re.S)
    if count != 1:
        raise SystemExit(f"Expected one README match for {pattern!r}, found {count}")
    return text


def update_readme(text, tide, prs):
    merged = [p for p in prs if p["state"] == "merged"]
    review = [p for p in prs if p["state"] == "open"]
    links = " ·\n".join(
        f'<a href="https://github.com/{p["repo"]}/pull/{p["number"]}">{p["repo"].split("/")[1]}#{p["number"]}</a>'
        for p in merged + review
    )
    text = replace_once(
        r"\d+ Tide releases, [\d,]+\+ downloads, \d+ merged",
        f"{tide['releases']} Tide releases, {tide['downloads']:,}+ downloads, {len(merged)} merged", text)
    text = replace_once(r"\d+ merged, \d+ in review", f"{len(merged)} merged, {len(review)} in review", text)
    return replace_once(r"<!-- prs:start -->.*<!-- prs:end -->", f"<!-- prs:start -->\n{links}\n<!-- prs:end -->", text)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    data["tide"] = tide_numbers()
    for pr in data["prs"]:
        pr["state"] = pr_state(pr)
    readme = update_readme(README.read_text(encoding="utf-8"), data["tide"], data["prs"])
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    README.write_text(readme, encoding="utf-8", newline="\n")
    print(data["tide"], [(p["repo"], p["state"]) for p in data["prs"]])


if __name__ == "__main__":
    main()
