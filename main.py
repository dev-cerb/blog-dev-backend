from fastapi import FastAPI
from datetime import datetime, timezone
import uuid

app = FastAPI(
    title="DevBlog API",
    version="1.0.0",
)

posts = [{
    "id": str(uuid.uuid4()),
    "title": "O que é React?",
    "content": "React é uma biblioteca JavaScript criada pelo Facebook para construir interfaces",
    "flag": ["react", "frontend"],
    "created_at": datetime.now(timezone.utc).isoformat()
},]

@app.get('/')
def hello():
    return {"message": "Hello World!"}

@app.get('/posts')
def post():
    return posts