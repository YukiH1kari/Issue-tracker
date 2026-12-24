# Good First Issue Alert

Watches GitHub repos for new, unassigned `good first issue` issues and shows a pop-up. It comments only if you click **Yes**.

## Requirements

- Windows
- Python 3 (no extra packages)
- A GitHub account

## Get your API key (personal access token)

1. On GitHub, click your profile picture, then **Settings**.
2. In the left sidebar, click **Developer settings** (at the bottom).
3. Open **Personal access tokens** → **Tokens (classic)**.
4. Click **Generate new token** → **Generate new token (classic)**.
5. Add a note such as `issue alert` and set an expiry, for example 30 days.
6. Under **Select scopes**, tick only **public_repo**.
7. Click **Generate token** and copy it. GitHub shows it only once.

**Never put your token in the code or commit it.** If it leaks, delete it on GitHub.

## Setup

1. Download `issue_claim.py`.
2. Add the repos you want to `REPOS` as `"owner/name",`. You can also edit `LABEL` and `MESSAGE`.
3. Open Command Prompt in the same folder and run:

```bat
set GITHUB_TOKEN=your_token_here
python issue_claim.py
```

In PowerShell, use `$env:GITHUB_TOKEN="your_token_here"` for the first line.

Keep the window open (minimised is fine) and your PC awake. Press Ctrl+C to stop.

## How it works

- Checks about every 30 seconds.
- Ignores issues already open when you start it.
- Skips issues that are already assigned.
- Doesn't offer to post if you're assigned to, or have commented on, another open issue in that repo.

## Please use it responsibly

Read the issue before clicking **Yes**, claim only what you'll finish, and follow each project's contributing guide. Don't change the script to comment automatically.
