
from fastapi import FastAPI
from truthbrush import Api

app = FastAPI(title="Truth Feed")

@app.get("/")
def home():
    return {"status": "Truth Feed is running"}

@app.get("/feed")
def feed():
    api = Api(
        username=None,
        password=None,
        token=None,
        require_auth=False
    )

    result = api.trending()

    if isinstance(result, dict):
        posts = (
            result.get("truths")
            or result.get("statuses")
            or result.get("posts")
            or []
        )
    else:
        posts = result or []

    formatted = []

    for post in posts:
        account = post.get("account") or {}

        formatted.append({
            "username": account.get("username", "Unknown"),
            "text": post.get("content", ""),
            "created_at": post.get("created_at", ""),
            "url": post.get("url", "")
        })

    return {"posts": formatted}
