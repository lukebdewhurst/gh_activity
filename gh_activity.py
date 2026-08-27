from argparse import ArgumentParser
from datetime import datetime
from http.client import HTTPSConnection
import json
import sys

HOST = "api.github.com"

parser = ArgumentParser()
parser.add_argument("user", help="GitHub username")
ns = parser.parse_args()

con = HTTPSConnection(HOST)
con.request("GET", f"/users/{ns.user}/events", headers={
    "Host": HOST,
    "User-Agent": f"Python/{sys.version}"
})
activity = json.loads(con.getresponse().read().decode())

for event in activity:
    msg = None
    repo = event["repo"]["name"]
    created_at = datetime.fromisoformat(event["created_at"])

    # Event types reference:
    # https://docs.github.com/en/rest/using-the-rest-api/github-event-types
    match event["type"]:
        case "CreateEvent":
            msg = f"Created {repo}"
        case "DeleteEvent":
            msg = f"Deleted {repo}"
        case "DiscussionEvent":
            msg = f"Created discussion in {repo}"
        case "ForkEvent":
            msg = f"Forked {repo}"
        case "GollumEvent":
            msg = f"Created wiki in {repo}"
        case "IssueCommentEvent":
            msg = f"Commented on an issue in {repo}"
        case "IssuesEvent":
            msg = f"Created a new issue in {repo}"
        case "MemberEvent":
            msg = f"Added member to {repo}"
        case "PublicEvent":
            msg = f"Made {repo} public"
        case "PullRequestEvent":
            msg = f"Opened a pull request in {repo}"
        case "PullRequestReviewEvent":
            msg = f"Reviewed a pull request in {repo}"
        case "PullRequestReviewCommentEvent":
            msg = f"Commented on a pull request in {repo}"
        case "PushEvent":
            msg = f"Pushed a commit to {repo}"
        case "ReleaseEvent":
            msg = f"Released {repo}"
        case "WatchEvent":
            msg = f"Starred {repo}"

    print(f"{created_at.strftime("%a %d %b %Y, %I:%M%p")} - {msg}")
