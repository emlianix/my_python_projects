name = input()
clss = input()
health = int(input())
armor = int(input())
base_dmg = float(input())

print('=== Создание героя ===')
print()
print(f'Имя: {name}')
print(f'Класс: {clss}')
print(f'Здоровье: {health}, Броня: {armor}, Урон: {base_dmg}')

print(max(0, health))

