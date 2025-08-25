from .db import db

class Category(db.Model):
    __tablename__ = "Category"
    category_id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)

class Product(db.Model):
    __tablename__ = "Product"
    product_id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category_id = db.Column(
        db.String(50),
        db.ForeignKey("Category.category_id"),
        default="cat-000000"
    )
    description = db.Column(db.Text)
    price = db.Column(db.Numeric(10,2))
    life_time = db.Column(db.Integer)
    additional_details = db.Column(db.JSON)
    is_clearance = db.Column(db.Boolean, default=False)
    creation_date = db.Column(db.DateTime)
