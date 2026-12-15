from math import sqrt

name = input("Name: ")
clss = input("Class: ")
health = int(input("Health: "))
armor = int(input("Armor: "))
base_dmg = float(input("Base damage: "))

print()
print("=== Hero creation ===")
print(f"Name: {name}")
print(f"Class: {clss}")
print(f"Health: {health}, Armor: {armor}, Damage: {base_dmg}")

print()
guard_health = int(input("Guard health: "))
guard_armor = int(input("Guard armor: "))
guard_base_dmg = float(input("Guard damage: "))
magic_dmg = base_dmg * 1.5 - guard_armor

guard_health -= max(0, magic_dmg)
guard_attack_dmg = guard_base_dmg * 1.2 - armor
health -= max(0, guard_attack_dmg)

print()
print(f"=== Magical confrontation ===")
print(f"{name} used a magic attack and dealt {max(0, magic_dmg):.1f} damage to the guard!")
print(f"The guard's health is now: {max(0, guard_health):.1f}")
print(f"The guard attacked the hero and dealt {max(0, guard_attack_dmg):.1f} damage!")
print(f"The hero's health is now: {max(0, health):.1f}")

print()
copper_initial = int(input("Loot: ").strip())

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
print()
print("=== Loot ===")
print(f"Weight before exchange: {round(total_weight_before, 2)}")
print(f"Gold: {gold}, Silver: {silver}, Copper: {copper}")
print(f"Weight after exchange: {round(total_weight, 2)}")

print()
x1 = float(input("My x coordinates: "))
y1 = float(input("My y coordinates: "))
x2 = float(input("Nearest settlement x: "))
y2 = float(input("Nearest settlement y: "))
distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print()
print("=== I'm free! ===")
print(f"The distance between me ({x1}; {y1}) and the nearest settlement ({x2}; {y2}) is {distance:.2f} units")

n1 = int(input("Number of grass 1 stems: "))
p1 = int(input("Single stem of grass 1 cost (in copper): "))
n2 = int(input("Number of grass 2 stems: "))
p2 = int(input("Single stem of grass 2 cost (in copper): "))
n3 = int(input("Number of grass 3 stems: "))
p3 = int(input("Single stem of grass 3 cost (in copper): "))

profit1 = n1 * p1
profit2 = n2 * p2
profit3 = n3 * p3
max_profit = max(profit1, profit2, profit3)

print()
print("=== Grasses and herbs ===")
print(f"Expected profit: {max_profit} copper")

# --- ввод требований стражников ---
print()
gold_tax = int(input("Tax in gold: "))
silver_tax = int(input("Tax in silver: "))
copper_tax = int(input("Tax in copper: "))

# --- сколько не хватает ---
lack_gold = max(0, gold_tax - gold)
lack_silver = max(0, silver_tax - silver)
lack_copper = max(0, copper_tax - copper)

# --- вывод ---
print()
print("=== Give a penny! ===")
print(f"Required amount: Gold: {gold_tax}, Silver: {silver_tax}, Copper: {copper_tax}")
print(f"Missing: Gold: {lack_gold}, Silver: {lack_silver}, Copper: {lack_copper}")

print()
new_name = input("New name: ")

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

print()
print(f"=== The outcome of the adventure ===")
print(f"Hero new name: {new_name}")
print(f"Remaining health: {round(health, 1)}")
print(f"Gold: {gold}, Silver: {silver}, Copper: {copper}")
print(f"Total weight of equipment: {round(total_weight_after, 2)} units")