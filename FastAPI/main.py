from fastapi import FastAPI

app = FastAPI(title="Bookmarks Api")

bookmarks = [
    {"id": 1, "title": "Python Tutorial", "category": "technology"},
    {"id": 2, "title": "Football News", "category": "sports"},
    {"id": 3, "title": "FastAPI Guide", "category": "technology"},
    {"id": 4, "title": "Cricket Updates", "category": "sports"},
]

@app.get("/")
async def root():
    return {"message": "Welcome to Bookmarks API"}

@app.get("/bookmarks/{bookmark_id}")
async def get_bookmark(bookmark_id: int):
    return {
        "bookmark_id": bookmark_id,
        "title": "Learning FastApi"
    }

@app.get("/users/{user_id}/bookmarks/{bookmark_id}")
async def get_user_bookmark(user_id: int, bookmark_id: int):
    return {
        "user_id": user_id,
        "bookmark_id": bookmark_id,
    }

@app.get("/bookmarks")
async def get_bookmarks(
    category: str = "all",
    limit: int = 10
):
    if category == "all":
        filtered = bookmarks
    else:
        filtered = [
            bookmark for bookmark in bookmarks
            if bookmark["category"] == category
        ]
    
    return filtered[:limit]