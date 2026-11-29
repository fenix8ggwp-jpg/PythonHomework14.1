import pytest
from src.models import Product, BaseProduct, Smartphone, LawnGrass, Category, CategoryIterator, load_data_from_json


# --- ФИКСТУРЫ ---
@pytest.fixture
def product_1():
    return Product("Яблоко", "Вкусное", 50, 10)


@pytest.fixture
def product_2():
    return Product("Груша", "Сладкая", 80, 5)


@pytest.fixture
def smartphone_1():
    return Smartphone("iPhone", "Смартфон", 100000, 2, 100, "13 Pro", 256, "Black")


@pytest.fixture
def smartphone_2():
    return Smartphone("Samsung", "Смартфон", 80000, 3, 90, "S21", 128, "White")


@pytest.fixture
def lawn_grass_1():
    return LawnGrass("Трава", "Газонная", 1000, 50, "Россия", "10 дней", "Зеленый")


# --- ТЕСТЫ СТАРОГО ФУНКЦИОНАЛА ---
def test_product_initialization(product_1):
    assert product_1.name == "Яблоко"
    assert product_1.price == 50
    assert product_1.quantity == 10


def test_category_initialization():
    Category.total_categories = 0
    Category.total_products = 0
    cat = Category("Фрукты", "Свежие")
    assert cat.name == "Фрукты"
    assert Category.total_categories == 1


def test_add_product_to_category(product_1):
    Category.total_products = 0
    cat = Category("Фрукты", "Свежие")
    cat.add_product(product_1)
    assert "Яблоко" in cat.products
    assert Category.total_products == 1


def test_product_str(product_1):
    assert str(product_1) == "Яблоко, 50 руб. Остаток: 10 шт."


def test_product_add_old_logic(product_1, product_2):
    assert product_1 + product_2 == 900


def test_product_price_setter_valid(product_1):
    product_1.price = 150
    assert product_1.price == 150


def test_product_price_setter_invalid(capsys, product_1):
    product_1.price = -50
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


# --- ТЕСТЫ НОВОГО ФУНКЦИОНАЛА (Задания 1, 2, 3) ---
def test_smartphone_initialization(smartphone_1):
    assert smartphone_1.model == "13 Pro"
    assert smartphone_1.memory == 256
    assert smartphone_1.color == "Black"
    assert smartphone_1.efficiency == 100


def test_lawn_grass_initialization(lawn_grass_1):
    assert lawn_grass_1.country == "Россия"
    assert lawn_grass_1.germination_period == "10 дней"
    assert lawn_grass_1.color == "Зеленый"


def test_add_same_types(smartphone_1, smartphone_2):
    assert smartphone_1 + smartphone_2 == 440000


def test_add_different_types_error(smartphone_1, lawn_grass_1):
    with pytest.raises(TypeError):
        _ = smartphone_1 + lawn_grass_1
    with pytest.raises(TypeError):
        _ = lawn_grass_1 + smartphone_1


def test_add_invalid_object_to_category():
    cat = Category("Электроника", "Гаджеты")
    with pytest.raises(TypeError):
        cat.add_product("Просто строка")
    with pytest.raises(TypeError):
        cat.add_product(12345)


def test_add_heirs_to_category(smartphone_1, lawn_grass_1):
    cat = Category("Разное", "Товары")
    cat.add_product(smartphone_1)
    cat.add_product(lawn_grass_1)
    assert "iPhone" in cat.products
    assert "Трава" in cat.products


# --- ТЕСТЫ ДЛЯ МИКСИНА И АБСТРАКТНОГО КЛАССА ---
def test_logging_mixin_output(capsys):
    product = Product("Тестовый товар", "Описание", 500, 2)
    captured = capsys.readouterr()
    assert "Создан объект класса Product" in captured.out


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("Тест", "Описание", 100, 1)


# --- ТЕСТЫ ДЛЯ ИТЕРАТОРА И ЗАГРУЗКИ ИЗ JSON ---
def test_category_iterator(smartphone_1, smartphone_2):
    cat = Category("Электроника", "Гаджеты")
    cat.add_product(smartphone_1)
    cat.add_product(smartphone_2)

    iterator = CategoryIterator(cat)
    products = list(iterator)

    assert len(products) == 2
    assert products[0].name == "iPhone"
    assert products[1].name == "Samsung"


def test_load_data_from_json(tmp_path):
    # Создаем временный JSON файл для теста
    json_data = '''[
        {
            "name": "Электроника",
            "description": "Гаджеты",
            "products": [
                {"name": "Телефон", "description": "Хороший", "price": 1000, "quantity": 5}
            ]
        }
    ]'''
    file_path = tmp_path / "test_data.json"
    file_path.write_text(json_data, encoding='utf-8')

    categories = load_data_from_json(str(file_path))

    assert len(categories) == 1
    assert categories[0].name == "Электроника"
    assert len(categories[0].get_products()) == 1