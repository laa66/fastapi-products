from sqlalchemy.orm import Session
from sqlalchemy import or_
from . import models, schemas

def get_products(
    db: Session, skip: int = 0, limit: int = 10,
    category: str = None, min_price: float = None, max_price: float = None,
    search: str = None, sort: str = "id_asc"
):
    query = db.query(models.Product)
    
    if category:
        query = query.filter(models.Product.category == category)
    if min_price is not None:
        query = query.filter(models.Product.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Product.price <= max_price)
    if search:
        search_term = f"%{search}%"
        query = query.filter(or_(models.Product.name.ilike(search_term),
                                 models.Product.description.ilike(search_term)))
    
    if sort == "price_asc":
        query = query.order_by(models.Product.price.asc())
    elif sort == "price_desc":
        query = query.order_by(models.Product.price.desc())
    else:
        query = query.order_by(models.Product.id.asc())

    return query.offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
