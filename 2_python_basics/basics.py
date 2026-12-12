print("1. Типи даних")

a = "змінна з текстом"
a1 = "a"
b = 1
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]
d = {"a": "Слово", "b": 1}
e = ("a", a)
f = {"ss", a}

print("str:", a)
print("str:", a1)
print("int:", b)
print("float:", b1)
print("list:", c)
print("dict:", d)
print("tuple:", e)
print("set:", f)

print("2. Константи і зарезервовані слова")

print("Перша константа:", True)
print(f"Друга константа: {False}")
print("Третя константа:", None)
print("Кілька зарезервованих слів: if, else, for, while, def")

print("3. Вбудовані функції")

print(abs(-12.5), "є рівним", abs(12.5))
print("Порівняння:", abs(-12.5) == abs(12.5))
print("Довжина тексту:", len(a))
print("Більше з 3 і 7:", max(3, 7))

print("4. Цикли")

letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")

n = 1
while n <= 3:
    print("while:", n)
    n = n + 1

print("5. Розгалуження")

mark = 4
if mark >= 4:
    print("Оцінка добра")
elif mark == 3:
    print("Оцінка задовільна")
else:
    print("Потрібно ще повчити")

print("6. try, except, finally")

A = 0
try:
    print("Що буде якщо", 10 / A, "?")
except Exception as e:
    print("Помилка:", e)
finally:
    print("Цей рядок виконується завжди")

print("7. with")

with open("note.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file):
        print(number, line.strip())

print("8. Лямбда")


def add(x, y):
    return x + y


add_lambda = lambda x, y: x + y

print("Звичайна функція:", add(2, 3))
print("Лямбда:", add_lambda(2, 3))
