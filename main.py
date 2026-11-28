from src.models import Product, Category

if __name__ == '__main__':
    print("--- Проверка задания 1 (нулевое количество) ---")
    try:
        bad_product = Product("Брак", "Пустышка", 100, 0)
    except ValueError as e:
        print(f"Ошибка при создании: {e}")

    print("\n--- Проверка задания 2 (средняя цена) ---")
    cat = Category("Электроника", "Гаджеты")
    print(f"Средняя цена пустой категории: {cat.average_price()} руб.")

    cat.add_product(Product("Товар 1", "Описание", 100, 5))
    cat.add_product(Product("Товар 2", "Описание", 300, 2))
    print(f"Средняя цена после добавления: {cat.average_price()} руб.")
