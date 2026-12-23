"""Track stable upstream developer releases; never install or execute assets."""
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

SOURCES = {
    "Bun": ("oven-sh/bun", r"bun-v\d+\.\d+\.\d+"),
    "Composer": ("composer/composer", r"\d+\.\d+\.\d+"),
    "Laravel": ("laravel/framework", r"v\d+\.\d+\.\d+"),
    "Rust": ("rust-lang/rust", r"\d+\.\d+\.\d+"),
    "Tauri": ("tauri-apps/tauri", r"tauri-v\d+\.\d+\.\d+"),
    "TypeScript": ("microsoft/TypeScript", r"v\d+\.\d+\.\d+"),
}
def get_json(url):
    headers = {"User-Agent": "daily-dev-activity", "Accept": "application/json"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
        headers["Accept"] = "application/vnd.github+json"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)

def stable_release(releases, pattern):
    valid = [r for r in releases if not r.get("draft") and not r.get("prerelease")
             and re.fullmatch(pattern, r.get("tag_name", "")) and r.get("published_at")]
    if not valid:
        raise ValueError("No qualifying stable release found in the requested range")
    return max(valid, key=lambda r: tuple(map(int, re.findall(r"\d+", r["tag_name"]))))

def node_lts(entries):
    valid = [r for r in entries if r.get("lts") and re.fullmatch(r"v\d+\.\d+\.\d+", r.get("version", ""))]
    if not valid:
        raise ValueError("No Node.js LTS release found")
    return max(valid, key=lambda r: tuple(map(int, re.findall(r"\d+", r["version"]))))

def main():
    catalog = {}
    for name, (repo, pattern) in SOURCES.items():
        releases = get_json(f"https://api.github.com/repos/{repo}/releases?per_page=100")
        latest = stable_release(releases, pattern)
        catalog[name] = {"version": latest["tag_name"], "published": latest["published_at"],
                         "release": latest["html_url"]}
    node = node_lts(get_json("https://nodejs.org/dist/index.json"))
    catalog["Node.js LTS"] = {"version": node["version"], "published": node["date"],
                              "release": "https://nodejs.org/en/blog/release/" + node["version"]}
    path = Path("catalog/releases.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(catalog, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Verified {len(catalog)} upstream release records.")

if __name__ == "__main__":
    main()
