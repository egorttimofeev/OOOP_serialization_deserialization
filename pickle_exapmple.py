import pickle

class Student:    
    def __init__(self, name, grades):
        self.name = name #имя студента
        self.grades = grades  #список оценок
    
    def average(self): #средний балл оценок
        return sum(self.grades) / len(self.grades) if self.grades else 0
    
    def __repr__(self):
        return f"Student(name='{self.name}', grades={self.grades})"

students = [
    Student("Иванов", [5, 4, 5, 4]),
    Student("Петров", [3, 4, 4, 5]),
    Student("Сидоров", [5, 5, 5, 5]),
]

print("=== Исходные данные ===")
for s in students:
    print(f"{s.name}: средний балл = {s.average():.2f}")

with open("students.pkl", "wb") as f: 
    pickle.dump(students, f) #сохранение в файл
print("\nДанные сохранены в 'students.pkl'")


with open("students.pkl", "rb") as f:
    loaded_students = pickle.load(f) #загрузка из файла

print("\n=== Загруженные данные ===")
for s in loaded_students:
    print(f"{s.name}: средний балл = {s.average():.2f}")


#сериализация и десериализация(pickle.dumps и pickle.loads)
one_student = Student("Козлов", [4, 4, 5])

#в байты
bytes_data = pickle.dumps(one_student)
print(f"\n=== Сериализация в байты ===")
print(f"Байты: {bytes_data[:50]}...")  #первые 50 байт

#из байтов обратно
restored = pickle.loads(bytes_data)
print(f"Восстановленный объект: {restored}")