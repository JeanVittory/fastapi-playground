from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import create_db_and_tables, get_async_session, Post
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health-check")
def health_check():
    return {"message": "Hello, world!"}

text_posts = {
    1: {
        "title": "First Post",
        "content": "Cool post"
    },
    2: {
        "title": "Second Post",
        "content": "Another interesting post"
    },
    3: {
        "title": "Python Tips",
        "content": "Useful tips for writing clean Python code"
    },
    4: {
        "title": "Daily Thoughts",
        "content": "Sharing some thoughts from today"
    },
    5: {
        "title": "Tech News",
        "content": "Latest updates from the tech world"
    },
    6: {
        "title": "Learning Journey",
        "content": "What I learned while coding today"
    },
    7: {
        "title": "Best Practices",
        "content": "Guidelines for better software design"
    },
    8: {
        "title": "Debugging Story",
        "content": "How I fixed a tricky bug"
    },
    9: {
        "title": "Productivity Hacks",
        "content": "Simple tricks to stay focused"
    },
    10: {
        "title": "API Design",
        "content": "Thoughts on designing scalable APIs"
    },
    11: {
        "title": "Closing Notes",
        "content": "Final reflections for the day"
    }
}


@app.get("/posts")
def get_all_posts(limit:int=0) -> list[PostResponse]:
    posts = [PostResponse(**post) for post in text_posts.values()]
    if limit:
        return posts[:limit]
    return posts

@app.get("/posts/{id}")
def get_post(id:int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return PostResponse(**text_posts[id])

@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys()) + 1] = new_post
    return PostResponse(**new_post)

@app.delete("/posts/{id}")
def delete_post(id:int):
    if(id not in text_posts):
        raise HTTPException(status_code=404, detail="Post not found")
    deleted_post = text_posts.pop(id)
    return deleted_post