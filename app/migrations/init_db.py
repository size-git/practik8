import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from database.database import engine, SessionLocal
from database.models import Base, Category, Product

def create_tables():
    """Создание всех таблиц в базе данных"""
    Base.metadata.create_all(bind=engine)
    print("Таблицы успешно созданы")

def seed_data():
    """Заполнение базы данных начальными данными"""
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже данные
        if db.query(Category).count() > 0:
            print("База данных уже содержит данные")
            return
        
        # Создаем категории
        categories = [
            Category(name="Одежда", description="Модная одежда и аксессуары"),
            Category(name="Спорт", description="Спортивные товары и экипировка"),
            Category(name="Электроника", description="Современные гаджеты"),
            Category(name="Недвижимость", description="Жилая недвижимость"),
        ]
        
        db.add_all(categories)
        db.commit()
        
        # Создаем продукты
        products = [
            Product(
                name="Зип кофта Premium",
                description="Стильная кофта на молнии из качественного материала",
                price=2999.99,
                image_path="cards_photo/zip_cofta.jpg",
                category_id=1
            ),
            Product(
                name="Боксерские трусы Pro",
                description="Профессиональные боксерские трусы для тренировок",
                price=1499.99,
                image_path="cards_photo/box_trusi.jpg",
                category_id=2
            ),
            Product(
                name="Футбольное поле",
                description="Аренда футбольного поля с искусственным покрытием",
                price=5000.00,
                image_path="cards_photo/footbal_pitch.jpg",
                category_id=2
            ),
            Product(
                name="Apple iPhone",
                description="Последняя модель iPhone с передовыми технологиями",
                price=89999.99,
                image_path="cards_photo/apple.jpg",
                category_id=3
            ),
            Product(
                name="Загородный дом",
                description="Уютный дом в живописном месте",
                price=15000000.00,
                image_path="cards_photo/house.jpg",
                category_id=4
            ),
            Product(
                name="Альтуха Special",
                description="Эксклюзивный товар премиум класса",
                price=4999.99,
                image_path="cards_photo/altuxa.jpg",
                category_id=1
            ),
        ]
        
        db.add_all(products)
        db.commit()
        
        print("Данные успешно добавлены в базу")
        
    except Exception as e:
        print(f"Ошибка при заполнении базы данных: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    seed_data()
