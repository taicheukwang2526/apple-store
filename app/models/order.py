from datetime import datetime
from app import db

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    order_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(32), default='pending')
    
    # 關聯
    user = db.relationship('User', backref='orders')
    product = db.relationship('Product', backref='orders')
    
    def __repr__(self):
        return f'<Order {self.id} - User {self.user_id}>'
