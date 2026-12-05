# src/main.py
from src.models import load_data_from_json, Category, Smartphone, LawnGrass

if __name__ == "__main__":
    # 1. Создаем объекты
    phone1 = Smartphone("iPhone 15", "Флагман", 80000, 2, 100, "15 Pro", 256, "Черный")
    phone2 = Smartphone(
        "Samsung S24", "Флагман", 70000, 1, 95, "S24 Ultra", 512, "Серый"
    )
    grass = LawnGrass("Газон", "Для дачи", 1500, 10, "Россия", "14 дней", "Зеленый")

    # 2. Проверяем сложение (должно работать)
    print(f"Сумма смартфонов: {phone1 + phone2}")

    # 3. Проверяем категорию и добавление
    cat = Category("Электроника", "Гаджеты")
    cat.add_product(phone1)
    cat.add_product(phone2)

    print(f"\nКатегория: {cat}")
    print(f"Товары в категории:\n{cat.products}")

    # 4. Проверяем защиту (ошибки)
    print("\nПроверка защиты:")
    try:
        phone1 + grass  # Сложение разных типов
    except TypeError as e:
        print(f"Ожидаемая ошибка 1: {e}")

    try:
        cat.add_product("Просто строка")  # Добавление не-продукта
    except TypeError as e:
        print(f"Ожидаемая ошибка 2: {e}")
