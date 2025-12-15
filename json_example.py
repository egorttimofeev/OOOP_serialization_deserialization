import json

class Product:    
    def __init__(self, name, price, quantity):
        self.name = name  #название товара
        self.price = price  #цена товара
        self.quantity = quantity  #количество на складе
    
    def to_dict(self):  #преобразование объекта в словарь для JSON
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }
    
    @staticmethod
    def from_dict(data):  #создание объекта из словаря
        return Product(data["name"], data["price"], data["quantity"])
    
    def __repr__(self):
        return f"Product(name='{self.name}', price={self.price}, quantity={self.quantity})"

products = [
    Product("Ноутбук", 75000, 5),
    Product("Мышь", 1200, 25),
    Product("Клавиатура", 3500, 15),
]

print("=== Исходные товары ===")
for p in products:
    print(p)

with open("products.json", "w", encoding="utf-8") as f:
    data = [p.to_dict() for p in products]  #преобразование списка объектов в список словарей
    json.dump(data, f, ensure_ascii=False, indent=4)  #сохранение в файл
print("\nДанные сохранены в 'products.json'")


with open("products.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)  #загрузка из файла

loaded_products = [Product.from_dict(item) for item in loaded_data]  #преобразование словаря обратно в объекты

print("\n=== Загруженные товары ===")
for p in loaded_products:
    print(p)


#сериализация и десериализация (json.dumps и json.loads)
one_product = Product("Монитор", 18000, 8)

#в строку JSON
json_string = json.dumps(one_product.to_dict(), ensure_ascii=False, indent=2)
print(f"\n=== Сериализация в строку JSON ===")
print(json_string)

#из строки обратно
restored = Product.from_dict(json.loads(json_string))
print(f"\nВосстановленный объект: {restored}")