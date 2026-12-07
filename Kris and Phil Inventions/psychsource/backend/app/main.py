from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Anevine Discussion API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["GET"],
    allow_headers=["*"],
)


class Post(BaseModel):
    id: int
    condition: str
    age: str
    background: str
    kind: str
    author: str
    time: str
    title: str
    body: str
    votes: int
    comments: list[str]


# Temporary in-memory example data; the next step can move this to a database.
posts = [
    Post(
        id=1,
        condition="ADHD",
        age="18–24",
        background="Students",
        kind="Story",
        author="Anonymous",
        time="2 hours ago",
        title="The study routine that finally felt like mine",
        body=(
            "I stopped trying to copy everyone else’s schedule and started "
            "working in short bursts with proper breaks. It is not perfect, "
            "but it feels possible now."
        ),
        votes=128,
        comments=[
            "Small changes that fit you can make a real difference. Thanks for sharing."
        ],
    ),
    Post(
        id=2,
        condition="ADHD",
        age="25–34",
        background="Athletes",
        kind="Discussion",
        author="Jordan M.",
        time="5 hours ago",
        title="What helps you reset after a distracting day?",
        body=(
            "I’m curious what small routines help you get back on track, at "
            "work, at school, or in your own goals."
        ),
        votes=86,
        comments=[],
    ),
    Post(
        id=3,
        condition="ADHD",
        age="35+",
        background="Working professionals",
        kind="Perspective",
        author="Anonymous",
        time="Yesterday",
        title="A note to the version of me who thought they were behind",
        body=(
            "There is no single timeline for figuring things out. Finding "
            "tools that work for you is progress, even when it looks different "
            "from somebody else’s."
        ),
        votes=73,
        comments=["I needed to read this today."],
    ),
    Post(
        id=4,
        condition="Anxiety",
        age="18–24",
        background="Students",
        kind="Discussion",
        author="Sam R.",
        time="Yesterday",
        title="How do you make a new place feel less overwhelming?",
        body=(
            "Starting somewhere new next month. I’d love to hear what helped "
            "you settle in at your own pace."
        ),
        votes=54,
        comments=[],
    ),
    Post(
        id=5,
        condition="Autism",
        age="25–34",
        background="Working professionals",
        kind="Story",
        author="Anonymous",
        time="2 days ago",
        title="Finding a work rhythm that respects my energy",
        body=(
            "I have been learning to plan around what helps me focus, instead "
            "of treating rest as something I have to earn."
        ),
        votes=41,
        comments=[],
    ),
    Post(
        id=6,
        condition="Depression",
        age="35+",
        background="Working professionals",
        kind="Perspective",
        author="Alex T.",
        time="3 days ago",
        title="What showing up for yourself can look like",
        body=(
            "Some days my version of showing up is asking someone I trust to "
            "sit with me while I take one small step."
        ),
        votes=38,
        comments=[],
    ),
]


@app.get("/api/posts", response_model=list[Post])
def get_posts():
    return posts
