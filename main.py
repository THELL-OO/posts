from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import vote
from routers.posts import router as post_router
from routers.users import router as user_router
from routers.auth import router as login_router


app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post_router)
app.include_router(user_router)
app.include_router(login_router)
app.include_router(vote.router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}



