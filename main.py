# src/main.py
from src.models import Product, Smartphone, Category, LawnGrass

if __name__ == '__main__':
    print("--- Проверка работы миксина ---")
    # При создании объекта в консоль выведется информация о классе и параметрах
    p = Product("Продукт1", "Описание продукта", 1200, 10)

    print("\n--- Проверка наследования ---")
    phone = Smartphone("iPhone", "Смартфон", 80000, 2, 100, "15 Pro", 256, "Черный")

    print("\n--- Проверка категории ---")
    cat = Category("Электроника", "Гаджеты")
    cat.add_product(phone)
    print(f"В категории: {cat}")
