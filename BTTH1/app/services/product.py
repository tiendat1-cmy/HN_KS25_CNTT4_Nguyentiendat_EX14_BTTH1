from sqlalchemy.orm import Session
from app.models.product import Product
from fastapi import status


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product_by_id(db: Session, product_id: int):
    product = db.get(Product, product_id)
    if not product:
        return status.HTTP_404_NOT_FOUND
    return product


def create_product(db: Session, product_data: dict):
    new_product = Product(
        name=product_data.get("name"), price=product_data.get("price")
    )
    db.add(new_product)
    try:
        db.commit()
    except Exception:
        db.rollback()
        return status.HTTP_400_BAD_REQUEST
    db.refresh(new_product)
    return new_product


def update_product(db: Session, product_id: int, product_data: dict):
    product = db.get(Product, product_id)
    if not product:
        return status.HTTP_404_NOT_FOUND

    for key, value in product_data.items():
        if value is not None:
            setattr(product, key, value)

    try:
        db.commit()
    except Exception:
        db.rollback()
        return status.HTTP_400_BAD_REQUEST

    db.refresh(product)
    return product


def delete_product(db: Session, product_id: int):
    product = db.get(Product, product_id)
    if not product:
        return status.HTTP_404_NOT_FOUND

    db.delete(product)
    try:
        db.commit()
    except Exception:
        db.rollback()
        return status.HTTP_400_BAD_REQUEST

    return True