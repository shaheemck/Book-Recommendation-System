from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import json
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
from fastapi.responses import FileResponse

from recommender import get_recommendations
from retriever import get_chat_response

@app.get("/")
def read_index():
    return FileResponse("index.html")

# ✔ Fix: Enable CORS so browser/frontend can call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(request: Request):
    try:
        data = await request.json()
    except:
        return JSONResponse({"reply": "Invalid JSON format!"})

    user_message = data.get("message", "")
    bot_reply = get_chat_response(user_message)

    if "still learning" in bot_reply:
        # Fallback to book recommendation based on user message matching genres/titles
        books_rec = get_recommendations(user_message, books, top_k=3)
        if books_rec:
            titles = [f"'{b['title']}' by {b['author']}" for b in books_rec]
            bot_reply = "Here are some book recommendations for you: " + ", ".join(titles)

    return JSONResponse({"reply": bot_reply})

# ✔ Fix: Load books safely with error handling
try:
    with open("books.json", "r") as f:
        books = json.load(f)
except FileNotFoundError:
    books = []
    print("⚠ Warning: books.json not found, recommendations will be empty")

@app.post("/recommend")
async def recommend(request: Request):
    try:
        data = await request.json()
    except:
        return JSONResponse({"recommendations": []})

    genre = data.get("genre", "").lower()

    results = get_recommendations(genre, books)
    return JSONResponse({"recommendations": results})  
