"""Watch several repos for good first issues and comment only after you click Yes."""
import ctypes
import json
import os
import time
import urllib.parse
import urllib.request

API = "https://api.github.com"
REPOS = [
    "ML4SCI/DeepLense-AI-Scientist",
    # "owner/name",  # add more like this, keeping the quotes and comma
]
LABEL = "good first issue"
MESSAGE = ("Hi, I'd like to work on this issue. If nobody else is working on it, "
           "could you assign it to me? Thanks!")
TOKEN = os.environ.get("GITHUB_TOKEN")
if not TOKEN:
    raise SystemExit("Set GITHUB_TOKEN first.")


def call(path, data=None):
    request = urllib.request.Request(
        API + path,
        data=json.dumps(data).encode() if data else None,
        headers={"Authorization": f"Bearer {TOKEN}", "User-Agent": "issue-claim"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def watched():
    query = urllib.parse.urlencode({"labels": LABEL, "state": "open", "per_page": 100})
    return [i for repo in REPOS for i in call(f"/repos/{repo}/issues?{query}")
            if "pull_request" not in i]


def open_claims(me):
    """Open issues in this repo you are assigned to or have commented on."""
    found = set()
    for who in ("assignee", "commenter"):
        query = urllib.parse.urlencode({"q": f"repo:{REPO} is:issue is:open {who}:{me}"})
        found.update(i["number"] for i in call(f"/search/issues?{query}")["items"])
    return found


me = call("/user")["login"]
seen = {i["id"] for i in watched()}
print(f"Signed in as {me}. Watching {len(REPOS)} repo(s). Press Ctrl+C to stop.")
while True:
    time.sleep(30)
    try:
        for issue in watched():
            if issue["id"] in seen:
                continue
            seen.add(issue["id"])
            if issue["assignees"]:
                continue
            number = issue["number"]
            REPO = issue["repository_url"].split("/repos/")[1]
            print(f"\a\nNEW {REPO} #{number}: {issue['title']}\n{issue['html_url']}\n")
            print(issue["body"] or "(no description)")
            claims = open_claims(me)
            if claims:
                print(f"Not offering to post: you have open claims {sorted(claims)}.")
                continue
            text = f"{REPO} #{number}: {issue['title']}\n\nPost your comment?"
            if ctypes.windll.user32.MessageBoxW(0, text, "New good first issue", 0x40124) != 6:
                continue
            if call(f"/repos/{REPO}/issues/{number}")["assignees"]:
                print("Someone was assigned while you were reading. Not posted.")
                continue
            call(f"/repos/{REPO}/issues/{number}/comments", {"body": MESSAGE})
            print("Posted.")
    except (OSError, ValueError) as error:
        print("Request failed:", error)
