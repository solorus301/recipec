from fastapi import FastAPI
from app.routers import recipes

app = FastAPI(
    title="Книга рецептов API",
    description="API для управления кулинарными рецептами",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(recipes.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в книгу рецептов API"}

@app.get("/health")
async def check():
     return {"status": "healthy", "service": "recipe-book"}