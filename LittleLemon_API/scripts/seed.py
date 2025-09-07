from LittleLemon_API.models import Category, MenuItem
from django.db.models import F
import random

def run():
    print("Iniciando la carga de datos...")

    # Borra todos los datos existentes para evitar duplicados en cada ejecución
    MenuItem.objects.all().delete()
    Category.objects.all().delete()
    
    print("Datos existentes eliminados.")

    # 1. Crear categorías
    categories_data = [
        {"title": "Appetizers"},
        {"title": "Main Courses"},
        {"title": "Desserts"},
        {"title": "Drinks"},
        {"title": "Specials"},
    ]
    
    categories = []
    for data in categories_data:
        category, created = Category.objects.get_or_create(**data, slug=data['title'].lower().replace(" ", "-"))
        categories.append(category)
        print(f"Categoría '{category.title}' creada.")

    # 2. Crear 40 elementos del menú
    menu_items_data = [
        # Appetizers
        {"title": "Bruschetta", "price": 8.50, "featured": True, "category": "Appetizers"},
        {"title": "Caprese Salad", "price": 9.00, "featured": False, "category": "Appetizers"},
        {"title": "Garlic Bread", "price": 6.75, "featured": False, "category": "Appetizers"},
        {"title": "Fried Calamari", "price": 12.00, "featured": True, "category": "Appetizers"},
        {"title": "Artichoke Dip", "price": 10.25, "featured": False, "category": "Appetizers"},

        # Main Courses
        {"title": "Margherita Pizza", "price": 14.50, "featured": True, "category": "Main Courses"},
        {"title": "Spaghetti Carbonara", "price": 16.75, "featured": True, "category": "Main Courses"},
        {"title": "Grilled Salmon", "price": 22.00, "featured": False, "category": "Main Courses"},
        {"title": "Ribeye Steak", "price": 28.50, "featured": True, "category": "Main Courses"},
        {"title": "Chicken Alfredo", "price": 18.00, "featured": False, "category": "Main Courses"},
        {"title": "Vegan Lasagna", "price": 17.50, "featured": False, "category": "Main Courses"},
        {"title": "Mushroom Risotto", "price": 15.00, "featured": False, "category": "Main Courses"},
        {"title": "Lamb Chops", "price": 30.00, "featured": True, "category": "Main Courses"},
        {"title": "Shrimp Scampi", "price": 19.50, "featured": False, "category": "Main Courses"},

        # Desserts
        {"title": "Tiramisu", "price": 7.50, "featured": True, "category": "Desserts"},
        {"title": "Panna Cotta", "price": 6.50, "featured": False, "category": "Desserts"},
        {"title": "Chocolate Lava Cake", "price": 8.00, "featured": True, "category": "Desserts"},
        {"title": "Cheesecake", "price": 7.00, "featured": False, "category": "Desserts"},
        {"title": "Cannoli", "price": 5.50, "featured": False, "category": "Desserts"},
        {"title": "Lemon Tart", "price": 7.25, "featured": False, "category": "Desserts"},

        # Drinks
        {"title": "Espresso", "price": 3.00, "featured": False, "category": "Drinks"},
        {"title": "Latte", "price": 4.00, "featured": False, "category": "Drinks"},
        {"title": "Coca Cola", "price": 3.50, "featured": False, "category": "Drinks"},
        {"title": "Iced Tea", "price": 3.25, "featured": False, "category": "Drinks"},
        {"title": "Orange Juice", "price": 4.50, "featured": False, "category": "Drinks"},
        {"title": "Sparkling Water", "price": 3.00, "featured": False, "category": "Drinks"},

        # Specials
        {"title": "Chef's Pasta", "price": 25.00, "featured": True, "category": "Specials"},
        {"title": "Grilled Seabass", "price": 28.00, "featured": True, "category": "Specials"},
        {"title": "Vegetarian Platter", "price": 20.00, "featured": True, "category": "Specials"},
        {"title": "Mushroom Truffle Pizza", "price": 19.75, "featured": True, "category": "Specials"},
        {"title": "Duck Confit", "price": 32.00, "featured": True, "category": "Specials"},
    ]

    # Completa hasta 40 productos
    while len(menu_items_data) < 40:
        category = random.choice(categories)
        price = round(random.uniform(5.00, 35.00), 2)
        featured = random.choice([True, False])
        title = f"Item {len(menu_items_data) + 1}"
        menu_items_data.append({"title": title, "price": price, "featured": featured, "category": category.title})

    for item_data in menu_items_data:
        category_title = item_data.pop("category")
        category_obj = Category.objects.get(title=category_title)
        MenuItem.objects.create(category=category_obj, **item_data)
        print(f"Elemento de menú '{item_data['title']}' creado.")
    
    print("\nCarga de datos completa. La base de datos está poblada con categorías y 40 elementos del menú.")