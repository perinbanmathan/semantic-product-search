from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from search import semantic_search

app = FastAPI(title="Semantic Product Search")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "Semantic Search API running"}

@app.get("/search")
def search(query: str):
    return {
        "query": query,
        "results": semantic_search(query)
    }
