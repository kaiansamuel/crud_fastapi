from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def list_products(db: Session, skip: int = 0, limit: int = 100) -> list[models.Product]:
    statement = select(models.Product).offset(skip).limit(limit)
    return list(db.scalars(statement))


def get_product(db: Session, product_id: int) -> models.Product | None:
    return db.get(models.Product, product_id)


def create_product(db: Session, product: schemas.ProductCreate) -> models.Product:
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def update_product(
    db: Session,
    db_product: models.Product,
    product: schemas.ProductUpdate,
) -> models.Product:
    update_data = product.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_product, field, value)

    db.commit()
    db.refresh(db_product)
    return db_product


def delete_product(db: Session, db_product: models.Product) -> None:
    db.delete(db_product)
    db.commit()
