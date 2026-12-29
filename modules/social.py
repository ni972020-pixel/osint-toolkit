"""Quick social profile link aggregator (does not check existence)."""

from typing import Dict

TEMPLATES = {
    "github": "https://github.com/{}",
    "twitter_x": "https://x.com/{}",
    "instagram": "https://instagram.com/{}",
    "reddit": "https://reddit.com/user/{}",
    "tiktok": "https://tiktok.com/@{}",
    "youtube": "https://youtube.com/@{}",
    "twitch": "https://twitch.tv/{}",
    "linkedin": "https://linkedin.com/in/{}",
    "telegram": "https://t.me/{}",
    "vk": "https://vk.com/{}",
    "facebook": "https://facebook.com/{}",
    "medium": "https://medium.com/@{}",
    "devto": "https://dev.to/{}",
    "keybase": "https://keybase.io/{}",
    "steam": "https://steamcommunity.com/id/{}",
    "gitlab": "https://gitlab.com/{}",
}

def run(username: str) -> Dict:
    return {
        "username": username,
        "profiles": {name: tmpl.format(username) for name, tmpl in TEMPLATES.items()},
    }
