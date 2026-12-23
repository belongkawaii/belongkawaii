"""Collect public profile data, or reuse a saved snapshot for offline rendering."""
import json
import os
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

USER = "belongkawaii"
API = "https://api.github.com/"
SNAPSHOT = Path(__file__).with_name("activity.json")


def download(url):
    headers = {"User-Agent": f"{USER}-profile"}
    if url.startswith(API) and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read().decode("utf-8")


def github(path):
    return json.loads(download(API + path))


def calendar(html):
    """GitHub's public calendar supplies one named tooltip per dated cell."""
    cells = re.findall(r'data-date="([\d-]+)"[^>]*\bid="(contribution-day-component-[\d-]+)"', html)
    tips = dict(re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>(No|[\d,]+) contributions? on ', html))
    days = {day: 0 if tips[key] == 'No' else int(tips[key].replace(',', '')) for day, key in sorted(cells)}
    if not 365 <= len(days) <= 371 or (date.fromisoformat(max(days)) - date.fromisoformat(min(days))).days != len(days)-1:
        raise ValueError("Incomplete contribution calendar. Keeping the previous snapshot.")
    return days


def summarize(repos, languages, activity, searches):
    totals = Counter()
    for lang in languages:
        totals.update(lang)
    return dict(
        stats={**searches, "Stars": sum(r["stargazers_count"] for r in repos), "Repos": len(repos)},
        languages=dict(totals.most_common()),
        calendar=calendar(activity),
    )


def fetch():
    repos, page = [], 1
    while True:
        batch = github(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(r for r in batch if not r["fork"] and not r["private"])
        if len(batch) < 100:
            break
        page += 1
    # Exclude this generated profile from the language mix.
    languages = [github(f"repos/{USER}/{r['name']}/languages") for r in repos if r["name"] != USER]
    queries = {"Commits": "commits", "PRs": "issues", "Issues": "issues"}
    filters = {"Commits": "", "PRs": "+type:pr", "Issues": "+type:issue"}
    searches = {}
    for name, endpoint in queries.items():
        hit = github(f"search/{endpoint}?q=author:{USER}+is:public{filters[name]}&per_page=1")
        if hit.get("incomplete_results"):
            raise RuntimeError(f"Incomplete results for {name}")
        searches[name] = hit["total_count"]
    activity = download(f"https://github.com/users/{USER}/contributions")
    return summarize(repos, languages, activity, searches)


def load(refresh):
    if refresh:
        data = fetch()
        SNAPSHOT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        return data
    return json.loads(SNAPSHOT.read_text(encoding="utf-8"))
