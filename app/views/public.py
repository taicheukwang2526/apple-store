from flask import request, session, redirect, url_for, flash
from flask import Blueprint, render_template, send_file, current_app, abort
from flask_login import login_required, current_user
from app import db
from app.models.category import Category
from app.models.product import Product
from app.models.article import Article
from app.models.order import Order
import re
import os

public_bp = Blueprint('public', __name__)


@public_bp.route('/')
def index():
    categories = Category.query.order_by(Category.order_num).all()
    featured_products = Product.query.filter_by(is_featured=True).limit(6).all()
    latest_articles = Article.query.filter_by(is_published=True).order_by(Article.created_at.desc()).limit(3).all()
    
    return render_template('public/index.html', 
                           categories=categories,
                           featured_products=featured_products,
                           latest_articles=latest_articles)


@public_bp.route('/category/<int:category_id>')
def category(category_id):
    categories = Category.query.order_by(Category.order_num).all()
    category = Category.query.get_or_404(category_id)
    products = Product.query.filter_by(category_id=category_id).all()
    return render_template('public/category.html', categories=categories, category=category, products=products)


@public_bp.route('/product/<int:product_id>')
def product(product_id):
    categories = Category.query.order_by(Category.order_num).all()
    product = Product.query.get_or_404(product_id)
    articles = Article.query.filter_by(product_id=product_id, is_published=True).all()
    return render_template('public/product.html', categories=categories, product=product, articles=articles)


@public_bp.route('/products')
def products():
    categories = Category.query.order_by(Category.order_num).all()
    all_products = Product.query.all()
    return render_template('public/products.html', categories=categories, products=all_products)


@public_bp.route('/article/<int:article_id>')
def article(article_id):
    categories = Category.query.order_by(Category.order_num).all()
    article = Article.query.get_or_404(article_id)
    article.views += 1
    db.session.commit()
    return render_template('public/article.html', categories=categories, article=article)


@public_bp.route('/support')
def support():
    categories = Category.query.order_by(Category.order_num).all()
    articles = Article.query.filter_by(category='支援', is_published=True).limit(10).all()
    return render_template('public/support.html', categories=categories, articles=articles)


@public_bp.route('/search')
def search():
    categories = Category.query.order_by(Category.order_num).all()
    query = request.args.get('q', '')
    if query:
        results = Product.query.filter(
            Product.name.contains(query) | Product.description.contains(query)
        ).all()
    else:
        results = []
    return render_template('public/search_results.html', categories=categories, query=query, results=results)


@public_bp.route('/add-to-cart/<int:product_id>')
def add_to_cart(product_id):
    cart = session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        cart[product_id_str] += 1
        flash('已更新購物車數量', 'success')
    else:
        cart[product_id_str] = 1
        flash('商品已加入購物車', 'success')
    
    session['cart'] = cart
    return redirect(request.referrer or url_for('public.index'))


@public_bp.route('/cart')
def view_cart():
    categories = Category.query.order_by(Category.order_num).all()
    cart = session.get('cart', {})
    cart_items = []
    total = 0
    
    for product_id_str, quantity in cart.items():
        product = Product.query.get(int(product_id_str))
        if product:
            price_str = product.price
            price_match = re.search(r'[\d,]+', price_str)
            if price_match:
                price_val = float(price_match.group().replace(',', ''))
            else:
                price_val = 0.0
            subtotal = price_val * quantity
            cart_items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
            total += subtotal
    
    return render_template('public/cart.html', categories=categories, cart_items=cart_items, total=total)


@public_bp.route('/remove-from-cart/<int:product_id>')
def remove_from_cart(product_id):
    cart = session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        del cart[product_id_str]
        session['cart'] = cart
        flash('商品已從購物車移除', 'info')
    return redirect(url_for('public.view_cart'))


@public_bp.route('/checkout', methods=['POST'])
@login_required
def checkout():
    cart = session.get('cart', {})
    if not cart:
        flash('購物車是空的', 'warning')
        return redirect(url_for('public.view_cart'))
    
    for product_id_str, quantity in cart.items():
        order = Order(
            user_id=current_user.id,
            product_id=int(product_id_str),
            quantity=quantity,
            status='pending'
        )
        db.session.add(order)
    
    db.session.commit()
    session.pop('cart', None)
    flash('訂單已成功建立！感謝您的購買。', 'success')
    return redirect(url_for('public.orders'))


@public_bp.route('/orders')
@login_required
def orders():
    categories = Category.query.order_by(Category.order_num).all()
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.order_date.desc()).all()
    return render_template('public/orders.html', categories=categories, orders=user_orders)


@public_bp.route('/privacy')
def privacy():
    categories = Category.query.order_by(Category.order_num).all()
    return render_template('public/privacy.html', categories=categories)


@public_bp.route('/terms')
def terms():
    categories = Category.query.order_by(Category.order_num).all()
    return render_template('public/terms.html', categories=categories)


# ==============================================
# 終極圖片路由
# ==============================================
@public_bp.route('/img/<filename>')
def get_image(filename):
    if not filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
        abort(404)
    img_path = os.path.join(current_app.root_path, 'static', filename)
    if not os.path.exists(img_path):
        abort(404)
    response = send_file(img_path, mimetype='image/jpeg')
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response
