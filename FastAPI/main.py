from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="Bookmarks API")

class BookmarkCreate(BaseModel):
    title: str
    url: HttpUrl
    category: str
    description: str | None = None

class BookmarkResponse(BaseModel):
    id: int
    title: str
    url: HttpUrl
    category: str
    description: str | None = None

bookmarks = [
    {
        "id": 1,
        "title": "Python Tutorial",
        "url": "https://www.python.org/",
        "category": "technology",
        "description": "Learn Python"
    },
    {
        "id": 2,
        "title": "Football News",
        "url": "https://www.espn.com/",
        "category": "sports",
        "description": "Latest football news"
    },
    {
        "id": 3,
        "title": "FastAPI Guide",
        "url": "https://fastapi.tiangolo.com/",
        "category": "technology",
        "description": "Learn FastAPI"
    },
    {
        "id": 4,
        "title": "Cricket Updates",
        "url": "https://www.espncricinfo.com/",
        "category": "sports",
        "description": "Latest cricket updates"
    }
]

@app.get("/")
async def root():
    return {"message": "Welcome to Bookmarks API"}

@app.get(
    "/bookmarks",
    response_model=list[BookmarkResponse]
)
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

@app.get(
    "/bookmarks/{bookmark_id}",
    response_model=BookmarkResponse
)
async def get_bookmark(bookmark_id: int):

    for bookmark in bookmarks:
        if bookmark["id"] == bookmark_id:
            return bookmark

    raise HTTPException(
        status_code=404,
        detail="Bookmark not found"
    )

@app.get("/users/{user_id}/bookmarks/{bookmark_id}")
async def get_user_bookmark(
    user_id: int,
    bookmark_id: int
):
    return {
        "user_id": user_id,
        "bookmark_id": bookmark_id
    }

@app.post(
    "/bookmarks",
    response_model=BookmarkResponse,
    status_code=201
)
async def create_bookmark(bookmark: BookmarkCreate):

    new_bookmark = {
        "id": max(
            (item["id"] for item in bookmarks),
            default=0
        ) + 1,
        "title": bookmark.title,
        "url": str(bookmark.url),
        "category": bookmark.category,
        "description": bookmark.description
    }

    bookmarks.append(new_bookmark)

    return new_bookmark
