from src.lab08.models import make_student
from src.lab08.serialize import students_from_json, students_to_json

# 1. Загружаем существующий список (или начинаем с [], если файл ещё пустой/новый)
students = students_from_json("data/lab08/students_input.json")

# 2. Создаём студента и добавляем в список
s = make_student("Смирнов Алексей Дмитриевич", "2007-03-15", "БИВТ-26-6-1", 4.5)
students.append(s)

# 3. Записываем обновлённый список в выходной JSON-файл
students_to_json(students, "data/lab08/students_output.json")