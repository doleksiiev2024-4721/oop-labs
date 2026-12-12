from datetime import datetime

name = "Dmytro"
group = "KN-32"
city = "Lviv"
started = datetime.now()

print("Моя перша програма")
print(f"Студент: {name}")
print(f"Група: {group}")
print(f"Місто: {city}")
print(f"Час запуску: {started:%d.%m.%Y %H:%M:%S}")
print("Програма зберігає дані у змінних і виводить їх функцією print.")
