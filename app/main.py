from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel

from database.database import get_db
from database.models import Product, Category

app = FastAPI(title="Product Catalog API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Статические файлы (порядок важен!)
app.mount("/cards_photo", StaticFiles(directory="cards_photo"), name="cards_photo")
app.mount("/static", StaticFiles(directory="app/static", html=True), name="static")

# Pydantic модели
class CategorySchema(BaseModel):
    id: int
    name: str
    description: str | None
    
    class Config:
        from_attributes = True

class ProductSchema(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    image_path: str
    category_id: int
    category: CategorySchema
    
    class Config:
        from_attributes = True

from fastapi.responses import RedirectResponse

@app.get("/")
async def root():
    return RedirectResponse(url="/static/index.html")

@app.get("/products/all", response_model=List[ProductSchema])
async def get_all_products(db: Session = Depends(get_db)):
    """Получить все товары"""
    products = db.query(Product).all()
    return products

@app.get("/products/get/{id}", response_model=ProductSchema)
async def get_product_by_id(id: int, db: Session = Depends(get_db)):
    """Получить товар по ID"""
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Товар не найден")
    return product
