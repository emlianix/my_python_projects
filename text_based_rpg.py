from math import sqrt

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

guard_health = int(input())
guard_armor = int(input())
guard_base_dmg = float(input())
magic_dmg = base_dmg * 1.5 - guard_armor

guard_health -= max(0, magic_dmg)
guard_attack_dmg = guard_base_dmg * 1.2 - armor

health -= max(0, guard_attack_dmg)
print(f'=== Магическое противостояние ===')
print()
print(f'{name} использовал магическую атаку и нанёс стражнику {max(0, magic_dmg):.1f} урона!')
print(f'Здоровье стражника теперь: {guard_health:.1f}')
print(f'Стражник атаковал героя и нанёс {max(0, guard_attack_dmg):.1f} урона!')
print(f'Здоровье героя теперь: {max(0, health):.1f}')

copper_initial = int(input().strip())

# Курс обмена
copper_silver = 28
silver_gold = 12
copper_gold = silver_gold * copper_silver  # 336

# Вес монет
weight_c = 25.6
weight_s = 16.4
weight_g = 31.103

# 1. Общий вес до обмена
total_weight_before = copper_initial * weight_c

# 2. Последовательный обмен
gold = copper_initial // copper_gold
rem_after_gold = copper_initial % copper_gold

silver = rem_after_gold // copper_silver
copper = rem_after_gold % copper_silver

# 3. Общий вес после обмена
total_weight_after = (
    gold * weight_g +
    silver * weight_s +
    copper * weight_c
)

# 4. Вывод результата
print('=== Лут ===')
print()
print(f'Вес до обмена: {round(total_weight_before, 2)}')
print(f'Золото: {gold}, Серебро: {silver}, Медь: {copper}')
print(f'Вес после обмена: {round(total_weight_after, 2)}')

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print('=== Я свободен! ===')
print(f'Расстояние между мной ({x1}; {y1}) и ближайшим поселением ({x2}; {y2}) составляет {distance:.2f} точек')