from app import create_app, db
from app.models.category import Category
from app.models.product import Product
from app.models.user import User

app = create_app()

with app.app_context():
    Product.query.delete()
    Category.query.delete()
    db.session.commit()
    
    categories_data = [
        {'name': 'Mac', 'name_en': 'Mac', 'description': '探索 Mac 系列', 'icon': '💻', 'order_num': 1},
        {'name': 'iPad', 'name_en': 'iPad', 'description': '探索 iPad 系列', 'icon': '📱', 'order_num': 2},
        {'name': 'iPhone', 'name_en': 'iPhone', 'description': '探索 iPhone 系列', 'icon': '📱', 'order_num': 3},
        {'name': 'Watch', 'name_en': 'Watch', 'description': '探索 Apple Watch 系列', 'icon': '⌚', 'order_num': 4},
        {'name': 'Vision', 'name_en': 'Vision', 'description': '探索 Apple Vision Pro', 'icon': '🥽', 'order_num': 5},
        {'name': 'AirPods', 'name_en': 'AirPods', 'description': '探索 AirPods 系列', 'icon': '🎧', 'order_num': 6},
        {'name': 'TV 家居', 'name_en': 'TV & Home', 'description': '探索 Apple TV 與家居產品', 'icon': '📺', 'order_num': 7},
    ]
    
    categories = {}
    for cat_data in categories_data:
        cat = Category(**cat_data)
        db.session.add(cat)
        categories[cat_data['name']] = cat
    db.session.commit()
    
    # 使用穩定嘅 Apple 官方圖片（來自 apple.com 官網）
    products_data = [
        # Mac
        {'name': 'MacBook Air', 'subtitle': '超薄超快', 'description': 'M3 晶片，長達 18 小時電池續航力', 'price': 'HK$8,999 起', 'image_url': 'https://www.apple.com/v/macbook-air/a/images/overview/hero/hero_macbook_air_13__m3__bua3j5p6m8uq_large.jpg', 'category': 'Mac', 'is_featured': True},
        {'name': 'MacBook Pro', 'subtitle': '專業級性能', 'description': 'M3、M3 Pro 或 M3 Max 晶片', 'price': 'HK$12,999 起', 'image_url': 'https://www.apple.com/v/macbook-pro/a/images/overview/hero/hero_macbook_pro_14__m3__bu4b9q5b5wty_large.jpg', 'category': 'Mac', 'is_featured': True},
        {'name': 'iMac', 'subtitle': '一體式桌面電腦', 'description': 'M3 晶片，24 吋 4.5K Retina 顯示器', 'price': 'HK$9,999 起', 'image_url': 'https://www.apple.com/v/imac/a/images/overview/hero/hero_imac_24__m3__bu4b9q5b5wty_large.jpg', 'category': 'Mac', 'is_featured': False},
        {'name': 'Mac mini', 'subtitle': '桌面級性能', 'description': 'M2 或 M2 Pro 晶片', 'price': 'HK$4,599 起', 'image_url': 'https://www.apple.com/v/mac-mini/a/images/overview/hero/hero_mac_mini__m2__bu4b9q5b5wty_large.jpg', 'category': 'Mac', 'is_featured': False},
        # iPad
        {'name': 'iPad Pro', 'subtitle': '終極 iPad 體驗', 'description': 'M4 晶片，Ultra Retina XDR 顯示器', 'price': 'HK$7,999 起', 'image_url': 'https://www.apple.com/v/ipad-pro/a/images/overview/hero/hero_ipad_pro__m4__bu4b9q5b5wty_large.jpg', 'category': 'iPad', 'is_featured': True},
        {'name': 'iPad Air', 'subtitle': '輕薄強大', 'description': 'M2 晶片，Liquid Retina 顯示器', 'price': 'HK$4,799 起', 'image_url': 'https://www.apple.com/v/ipad-air/a/images/overview/hero/hero_ipad_air__m2__bu4b9q5b5wty_large.jpg', 'category': 'iPad', 'is_featured': True},
        {'name': 'iPad', 'subtitle': '多功能日常使用', 'description': 'A14 仿生晶片，10.9 吋顯示器', 'price': 'HK$3,499 起', 'image_url': 'https://www.apple.com/v/ipad-10.9/a/images/overview/hero/hero_ipad_10_9__bu4b9q5b5wty_large.jpg', 'category': 'iPad', 'is_featured': False},
        {'name': 'iPad mini', 'subtitle': '小巧便攜', 'description': 'A15 仿生晶片，8.3 吋顯示器', 'price': 'HK$3,999 起', 'image_url': 'https://www.apple.com/v/ipad-mini/a/images/overview/hero/hero_ipad_mini__bu4b9q5b5wty_large.jpg', 'category': 'iPad', 'is_featured': False},
        # iPhone
        {'name': 'iPhone 16 Pro', 'subtitle': '專業級 iPhone', 'description': 'A18 Pro 晶片，鈦金屬設計', 'price': 'HK$8,599 起', 'image_url': 'https://www.apple.com/v/iphone-16-pro/a/images/overview/hero/hero_iphone_16_pro__bu4b9q5b5wty_large.jpg', 'category': 'iPhone', 'is_featured': True},
        {'name': 'iPhone 16', 'subtitle': '新一代 iPhone', 'description': 'A18 晶片，全新相機設計', 'price': 'HK$6,899 起', 'image_url': 'https://www.apple.com/v/iphone-16/a/images/overview/hero/hero_iphone_16__bu4b9q5b5wty_large.jpg', 'category': 'iPhone', 'is_featured': True},
        {'name': 'iPhone 15', 'subtitle': '依然出色', 'description': 'A16 仿生晶片，動態島', 'price': 'HK$5,999 起', 'image_url': 'https://www.apple.com/v/iphone-15/a/images/overview/hero/hero_iphone_15__bu4b9q5b5wty_large.jpg', 'category': 'iPhone', 'is_featured': False},
        # Watch
        {'name': 'Apple Watch Series 10', 'subtitle': '更薄更輕', 'description': '更大顯示器，S10 SiP 晶片', 'price': 'HK$3,199 起', 'image_url': 'https://www.apple.com/v/apple-watch-series-10/a/images/overview/hero/hero_apple_watch_series_10__bu4b9q5b5wty_large.jpg', 'category': 'Watch', 'is_featured': True},
        {'name': 'Apple Watch Ultra 2', 'subtitle': '終極運動手錶', 'description': '49mm 鈦金屬錶殼', 'price': 'HK$6,399 起', 'image_url': 'https://www.apple.com/v/apple-watch-ultra-2/a/images/overview/hero/hero_apple_watch_ultra_2__bu4b9q5b5wty_large.jpg', 'category': 'Watch', 'is_featured': False},
        {'name': 'Apple Watch SE', 'subtitle': '超值之選', 'description': 'S8 SiP 晶片', 'price': 'HK$1,999 起', 'image_url': 'https://www.apple.com/v/apple-watch-se/a/images/overview/hero/hero_apple_watch_se__bu4b9q5b5wty_large.jpg', 'category': 'Watch', 'is_featured': False},
        # Vision
        {'name': 'Apple Vision Pro', 'subtitle': '空間運算時代', 'description': '革命性空間運算裝置', 'price': 'HK$27,999 起', 'image_url': 'https://www.apple.com/v/apple-vision-pro/a/images/overview/hero/hero_apple_vision_pro__bu4b9q5b5wty_large.jpg', 'category': 'Vision', 'is_featured': True},
        # AirPods
        {'name': 'AirPods Pro 2', 'subtitle': '專業級音質', 'description': '主動消噪，適應性音訊', 'price': 'HK$1,849', 'image_url': 'https://www.apple.com/v/airpods-pro/a/images/overview/hero/hero_airpods_pro_2__bu4b9q5b5wty_large.jpg', 'category': 'AirPods', 'is_featured': True},
        {'name': 'AirPods 4', 'subtitle': '新一代 AirPods', 'description': '全新設計，空間音訊', 'price': 'HK$1,099 起', 'image_url': 'https://www.apple.com/v/airpods-4/a/images/overview/hero/hero_airpods_4__bu4b9q5b5wty_large.jpg', 'category': 'AirPods', 'is_featured': False},
        {'name': 'AirPods Max', 'subtitle': '極致音質', 'description': '高傳真音訊，主動消噪', 'price': 'HK$4,599', 'image_url': 'https://www.apple.com/v/airpods-max/a/images/overview/hero/hero_airpods_max__bu4b9q5b5wty_large.jpg', 'category': 'AirPods', 'is_featured': False},
        # TV 家居
        {'name': 'Apple TV 4K', 'subtitle': '終極電視體驗', 'description': 'A15 仿生晶片，Dolby Vision', 'price': 'HK$1,299 起', 'image_url': 'https://www.apple.com/v/apple-tv-4k/a/images/overview/hero/hero_apple_tv_4k__bu4b9q5b5wty_large.jpg', 'category': 'TV 家居', 'is_featured': False},
        {'name': 'HomePod', 'subtitle': '沉浸式音響', 'description': '高傳真音質，空間感應', 'price': 'HK$2,299', 'image_url': 'https://www.apple.com/v/homepod/a/images/overview/hero/hero_homepod__bu4b9q5b5wty_large.jpg', 'category': 'TV 家居', 'is_featured': False},
        {'name': 'HomePod mini', 'subtitle': '小巧震撼', 'description': '360 度音響，智能助理', 'price': 'HK$749', 'image_url': 'https://www.apple.com/v/homepod-mini/a/images/overview/hero/hero_homepod_mini__bu4b9q5b5wty_large.jpg', 'category': 'TV 家居', 'is_featured': False},
    ]
    
    for prod_data in products_data:
        cat_name = prod_data.pop('category')
        prod = Product(**prod_data)
        prod.category_id = categories[cat_name].id
        db.session.add(prod)
    
    db.session.commit()
    print("✅ 種子數據更新完成！使用 Apple 官方穩定圖片")
