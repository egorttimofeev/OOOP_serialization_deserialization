# OOOP_serialization_deserialization
Сериализация (Pickling): 
Сериализация - это преобразование объекта (например, словаря, списка или класса) в формат, который можно сохранить в файл, отправить по сети или передать в базу данных.

Десериализация (Unpickling): 
Десериализация - это обратный процесс: восстановление объекта из сохранённого формата (текста, файла, байтов) обратно в рабочие данные программы.

# Pickle
Модуль pickle в Python предоставляет удобные функции для выполнения этих операций, однако его не рекомендуется использовать для данных из ненадежных источников из-за уязвимостей безопасности при десериализации, которая может выполнить произвольный код.

Функции модуля Pickle для сохранения/загрузки объектов:

pickle.dump(obj, file, protocol=None, *, fix_imports=True) - записывает сериализованный объект в файл. Дополнительный аргумент protocol указывает используемый протокол

pickle.dumps(obj, protocol=None, *, fix_imports=True) - возвращает сериализованный объект

pickle.load(file, *, fix_imports=True, encoding="ASCII", errors="strict") - загружает объект из файла

pickle.loads(bytes_object, *, fix_imports=True, encoding="ASCII", errors="strict") - загружает объект из потока байт


Модуль pickle также определяет несколько исключений:

pickle.PickleError
pickle.PicklingError - проблема с сериализацией объекта.
pickle.UnpicklingError - проблема с десериализацией объекта.


Пример программы с использованием Pickle находится в файле pickle_example.py

# JSON (JavaScript Object Notation):
JSON - это текстовый формат обмена данными, который легко читается (как компьютером, так и человеком), он широко используется в веб-разработке, API и конфигурационных файлах.

JSON принимает следующие типы данных:
Объекты (словари): {"key": "value"}
Массивы (списки): [1, 2, 3]
Строки: "text"
Числа: 42, 3.14
Логические значения: true, false
А также null 


Модуль json в Python:
Python предоставляет встроенный модуль json для работы с JSON-данными.

Основные функции:
json.dump(obj, file, indent=None) - записывает объект Python в файл в формате JSON
json.dumps(obj, indent=None) - преобразует объект Python в строку JSON
json.load(file) - загружает данные из JSON-файла в объект Python
json.loads(string) - преобразует строку JSON в объект Python

Параметр indent:  
Делает JSON более читаемым, добавляя отступы (например, indent=4).


Отличия JSON от Pickle:
JSON:
Формат: текстовый
Совместимость: работает с любым языком программирования
Безопасность: безопасен для использования
Типы данных: ограничен типами, приведенными выше

Pickle:
Формат: бинарный
Совместимость: только Python
Безопасность: небезопасен (может выполнить произвольный код)
Типы данных: поддерживает любые Python-объекты, включая пользовательские классы


Пример программы:
Простой пример работы с JSON находится в файле json_example.py


Источники:
https://pythonworld.ru/moduli/modul-pickle.html
https://habr.com/ru/companies/otus/articles/888262/
https://docs.python.org/3/library/json.html
https://www.json.org/json-ru.html
https://developer.mozilla.org/ru/docs/Learn/JavaScript/Objects/JSON
https://pythonworld.ru/moduli/modul-json.html
