# 📦 Сериализация и Десериализация в Python

Учебный проект для изучения работы с сохранением и восстановлением объектов в Python с использованием **Pickle** и **JSON**.

![Python](https://img.shields.io/badge/Python-3.7+-3776ab?style=for-the-badge&logo=python&logoColor=white)
![Pickle](https://img.shields.io/badge/Pickle-Binary-FF6B6B?style=for-the-badge)
![JSON](https://img.shields.io/badge/JSON-Text-FFD93D?style=for-the-badge)

---

## 🎯 Цель проекта

Понимание различий между форматами сериализации данных:
- **Pickle** — бинарный формат для Python-объектов
- **JSON** — текстовый формат для универсальной совместимости

---

## 📚 Основные концепции

### Сериализация (Pickling)
Сериализация — это преобразование объекта (словаря, списка, пользовательского класса) в формат, который можно сохранить в файл или передать по сети.

**Пример:** объект `Student` → байтовый поток → файл

### Десериализация (Unpickling)
Десериализация — обратный процесс: восстановление объекта из сохранённого формата.

**Пример:** файл → байтовый поток → объект `Student`

---

## 🔧 Модуль Pickle

### Когда использовать?
✅ Сохранение сложных Python-объектов (классы, функции)  
✅ Кэширование данных внутри Python-приложения  
❌ Обмен данными между различными языками  
❌ Хранение конфиденциальных данных (потенциальная уязвимость безопасности)

### Основные функции

```python
import pickle

# Сохранение объекта в файл
pickle.dump(obj, file)

# Получение объекта в виде байтов
pickle.dumps(obj)

# Загрузка объекта из файла
pickle.load(file)

# Восстановление объекта из байтов
pickle.loads(bytes_object)
```

### Пример: Сохранение студентов

```python
import pickle

class Student:    
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades
    
    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0

students = [
    Student("Иванов", [5, 4, 5, 4]),
    Student("Петров", [3, 4, 4, 5]),
]

# Сохранение в файл
with open("students.pkl", "wb") as f:
    pickle.dump(students, f)

# Загрузка из файла
with open("students.pkl", "rb") as f:
    loaded_students = pickle.load(f)

for s in loaded_students:
    print(f"{s.name}: средний балл = {s.average():.2f}")
```

### Исключения Pickle

```python
pickle.PickleError          # Общая ошибка
pickle.PicklingError        # Ошибка сериализации
pickle.UnpicklingError      # Ошибка десериализации
```

---

## 📄 Модуль JSON

### Когда использовать?
✅ Обмен данными между разными языками  
✅ REST API  
✅ Конфигурационные файлы  
✅ Хранение структурированных текстовых данных

### Поддерживаемые типы данных

| Python | JSON |
|--------|------|
| dict | object |
| list | array |
| str | string |
| int, float | number |
| True | true |
| False | false |
| None | null |

**Важно:** JSON не поддерживает пользовательские классы напрямую!

### Основные функции

```python
import json

# Сохранение в файл
json.dump(obj, file, indent=2)

# Получение строки JSON
json.dumps(obj, indent=2)

# Загрузка из файла
json.load(file)

# Восстановление из строки
json.loads(string)
```

### Пример: Работа с товарами

```python
import json

class Product:    
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    # Преобразование объекта в словарь для JSON
    def to_dict(self):
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }
    
    # Создание объекта из словаря
    @staticmethod
    def from_dict(data):
        return Product(data["name"], data["price"], data["quantity"])

products = [
    Product("Ноутбук", 75000, 5),
    Product("Мышь", 1200, 25),
]

# Сохранение в JSON
with open("products.json", "w", encoding="utf-8") as f:
    data = [p.to_dict() for p in products]
    json.dump(data, f, ensure_ascii=False, indent=4)

# Загрузка из JSON
with open("products.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
    products = [Product.from_dict(item) for item in loaded_data]
```

---

## 📊 Сравнение Pickle и JSON

| Характеристика | Pickle | JSON |
|---|---|---|
| **Формат** | Бинарный | Текстовый |
| **Читаемость** | ❌ Нечитаемо | ✅ Легко читать |
| **Совместимость** | Только Python | Универсальна |
| **Безопасность** | ⚠️ Небезопасен | ✅ Безопасен |
| **Типы данных** | Все Python-объекты | Только базовые типы |
| **Производительность** | Быстро | Медленнее |
| **Размер файла** | Меньше | Больше |

---

## 📁 Структура проекта

```
OOOP_serialization_deserialization/
├── pickle_example.py        # Пример с Pickle (класс Student)
├── json_example.py          # Пример с JSON (класс Product)
├── students.pkl             # Сохранённые студенты (Pickle)
├── products.json            # Сохранённые товары (JSON)
└── README.md               # Документация
```

---

## 🚀 Запуск примеров

### Пример с Pickle

```bash
python pickle_example.py
```

Результат:
```
=== Исходные данные ===
Иванов: средний балл = 4.50
Петров: средний балл = 4.00
Сидоров: средний балл = 5.00

=== Загруженные данные ===
Иванов: средний балл = 4.50
...
```

### Пример с JSON

```bash
python json_example.py
```

Результат:
```
=== Исходные товары ===
Product(name='Ноутбук', price=75000, quantity=5)
...

=== Загруженные товары ===
Product(name='Ноутбук', price=75000, quantity=5)
...
```

---

## 💡 Ключевые выводы

### Используйте Pickle когда:
- Нужно сохранить сложный Python-объект
- Данные используются только в Python
- Нужна максимальная производительность

### Используйте JSON когда:
- Нужна совместимость с другими языками
- Данные должны быть человекочитаемы
- Работаете с REST API
- Нужна безопасность

### Лучшая практика:
```python
# JSON для API и конфигов
with open("config.json", "w") as f:
    json.dump(config, f, indent=2)

# Pickle для внутреннего кэша
with open(".cache.pkl", "wb") as f:
    pickle.dump(cache_data, f)
```

---

## 📖 Источники

- [Python pickle документация](https://docs.python.org/3/library/pickle.html)
- [Python json документация](https://docs.python.org/3/library/json.html)
- [JSON.org](https://www.json.org/json-ru.html)
- [Pythonworld: Pickle](https://pythonworld.ru/moduli/modul-pickle.html)
- [Pythonworld: JSON](https://pythonworld.ru/moduli/modul-json.html)
