from app import db


class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False, index=True)
    subtitle = db.Column(db.String(256))
    description = db.Column(db.Text)
    price = db.Column(db.String(64))
    image_url = db.Column(db.String(512))
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))
    is_featured = db.Column(db.Boolean, default=False)
    order_num = db.Column(db.Integer, default=0)

    articles = db.relationship('Article', backref='product', lazy='dynamic')

    def __repr__(self):
        return f'<Product {self.name}>'
