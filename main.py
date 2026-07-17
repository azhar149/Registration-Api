from fastapi import FastAPI
from database import supabase
from routers.book_router import router as book_router
from routers.auth_router import router as auth_router

app = FastAPI(
    title="Supabase Demo",
    description="Supabase demo with FastAPI"
)
app.include_router(auth_router)
app.include_router(book_router)


@app.get('/', tags=["Root"])
def home():
    return {
        "message": "Supabase API is running"
    }