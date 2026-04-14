from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = '請先登入以訪問此頁面。'


def create_app(config_class=Config):
    app = Flask(__name__, static_folder='static', static_url_path='/static')
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app.models.user import User
    from app.models.category import Category
    from app.models.product import Product
    from app.models.article import Article
    from app.models.order import Order  # ✅ 加入呢行！

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.context_processor
    def inject_categories():
        from app.models.category import Category
        categories = Category.query.order_by(Category.order_num).all()
        return dict(categories=categories)

    from app.views.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.views.public import public_bp
    app.register_blueprint(public_bp)

    from app.views.admin import admin_bp
    app.register_blueprint(admin_bp)

    return app