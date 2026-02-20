import uvicorn
import sys
from pathlib import Path

# Добавляем папку app в путь
sys.path.insert(0, str(Path(__file__).parent / "app"))

from migrations.init_db import create_tables, seed_data

if __name__ == "__main__":
    print("Инициализация базы данных...")
    create_tables()
    seed_data()
    
    print("\nЗапуск сервера...")
    print("API документация: http://localhost:8000/docs")
    print("Сайт: http://localhost:8000")
    
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
