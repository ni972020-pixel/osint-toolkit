"""Username presence checker across popular platforms."""

import concurrent.futures
from typing import Dict, List

import requests

PLATFORMS = {
    "github": "https://github.com/{}",
    "twitter": "https://twitter.com/{}",
    "instagram": "https://www.instagram.com/{}/",
    "reddit": "https://www.reddit.com/user/{}",
    "tiktok": "https://www.tiktok.com/@{}",
    "youtube": "https://www.youtube.com/@{}",
    "twitch": "https://www.twitch.tv/{}",
    "linkedin": "https://www.linkedin.com/in/{}",
    "pinterest": "https://www.pinterest.com/{}/",
    "medium": "https://medium.com/@{}",
    "devto": "https://dev.to/{}",
    "keybase": "https://keybase.io/{}",
    "hackernews": "https://news.ycombinator.com/user?id={}",
    "steam": "https://steamcommunity.com/id/{}",
    "telegram": "https://t.me/{}",
    "vk": "https://vk.com/{}",
    "facebook": "https://www.facebook.com/{}",
    "snapchat": "https://www.snapchat.com/add/{}",
    "onlyfans": "https://onlyfans.com/{}",
    "patreon": "https://www.patreon.com/{}",
    "soundcloud": "https://soundcloud.com/{}",
    "spotify": "https://open.spotify.com/user/{}",
    "vimeo": "https://vimeo.com/{}",
    "flickr": "https://www.flickr.com/people/{}",
    "tumblr": "https://{}.tumblr.com",
    "wordpress": "https://{}.wordpress.com",
    "aboutme": "https://about.me/{}",
    "gitlab": "https://gitlab.com/{}",
    "bitbucket": "https://bitbucket.org/{}/",
    "sourceforge": "https://sourceforge.net/u/{}/profile/",
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def check_one(platform: str, url_template: str, username: str) -> Dict:
    url = url_template.format(username)
    try:
        r = requests.get(url, headers=HEADERS, timeout=8, allow_redirects=True)
        # Heuristic: 200 + not obvious "not found" pages
        exists = r.status_code == 200
        if exists and any(x in r.text.lower() for x in ["page not found", "doesn't exist", "user not found", "404"]):
            exists = False
        return {"platform": platform, "url": url, "exists": exists, "status": r.status_code}
    except Exception as e:
        return {"platform": platform, "url": url, "exists": False, "error": str(e)}

def run(username: str) -> Dict:
    results: List[Dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as executor:
        futures = {
            executor.submit(check_one, p, t, username): p
            for p, t in PLATFORMS.items()
        }
        for fut in concurrent.futures.as_completed(futures):
            results.append(fut.result())

    found = [r for r in results if r.get("exists")]
    return {
        "username": username,
        "checked": len(results),
        "found": len(found),
        "profiles": sorted(results, key=lambda x: (not x.get("exists", False), x["platform"])),
    }
