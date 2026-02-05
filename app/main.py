from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from . import models, schemas, crud, database

# Utwórz wszystkie tabele (opcjonalnie, ale lepiej przez Alembic)
# models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Products API")

# Dependency
get_db = database.get_db

@app.get("/products", response_model=List[schemas.Product])
def list_products(
    skip: int = 0, limit: int = 10,
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    search: Optional[str] = None,
    sort: str = Query("id_asc", regex="^(id_asc|price_asc|price_desc)$"),
    db: Session = Depends(get_db)
):
    return crud.get_products(db, skip, limit, category, min_price, max_price, search, sort)

@app.post("/products", response_model=schemas.Product)
def add_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)
