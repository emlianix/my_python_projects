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
total_weight = (
    gold * weight_g +
    silver * weight_s +
    copper * weight_c
)

# 4. Вывод результата
print('=== Лут ===')
print()
print(f'Вес до обмена: {round(total_weight_before, 2)}')
print(f'Золото: {gold}, Серебро: {silver}, Медь: {copper}')
print(f'Вес после обмена: {round(total_weight, 2)}')

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())
distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print('=== Я свободен! ===')
print()
print(f'Расстояние между мной ({x1}; {y1}) и ближайшим поселением ({x2}; {y2}) составляет {distance:.2f} точек')

n1 = int(input())
p1 = int(input())
n2 = int(input())
p2 = int(input())
n3 = int(input())
p3 = int(input())

profit1 = n1 * p1
profit2 = n2 * p2
profit3 = n3 * p3
max_profit = max(profit1, profit2, profit3)

print("=== Травушки-муравушки ===")
print()
print(f'Ожидаемая прибыль: {max_profit} медяков')

# --- ввод требований стражников ---
gold_tax = int(input())
silver_tax = int(input())
copper_tax = int(input())

# --- сколько не хватает ---
lack_gold = max(0, gold_tax - gold)
lack_silver = max(0, silver_tax - silver)
lack_copper = max(0, copper_tax - copper)

# --- вывод ---
print('=== Дай грош - не отгребёшь ===')
print()
print(f"Требуемая сумма: Золотые: {gold_tax}, Серебряные: {silver_tax}, Медные: {copper_tax}")
print(f"Не хватает: Золотые: {lack_gold}, Серебряные: {lack_silver}, Медные: {lack_copper}")

new_name = input()

# всё богатство в меди + прибыль от травы
total_copper = gold * copper_gold + silver * copper_silver + copper + max_profit

# налог в меди
total_copper -= gold_tax * copper_gold + silver_tax * copper_silver + copper_tax

# обратная конвертация
gold = total_copper // copper_gold
rem_after_gold = total_copper % copper_gold
silver = rem_after_gold // copper_silver
copper = rem_after_gold % copper_silver

total_weight_after = (
    gold * weight_g +
    silver * weight_s +
    copper * weight_c
)

print(f'=== Итог приключения ===')
print()
print(f'Новое имя героя: {new_name}')
print(f'Оставшееся здоровье: {round(health, 1)}')
print(f'Золотые: {gold}, Серебряные: {silver}, Медные: {copper}')
print(f'Общий вес инвентаря: {round(total_weight_after, 2)} единиц')