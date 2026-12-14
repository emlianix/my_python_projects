ore_per_day = int(input().rsplit(": ", 1)[1])
total_days = int(input().rsplit(": ", 1)[1])
sick_days = int(input().rsplit(": ", 1)[1])

print(f"{'Задача 1: Первая шахта':^30}")

if sick_days >= total_days:
    print("Чувствуете? Брехней попахивает!")
else:
    print(f"Руда: {ore_per_day * (total_days - sick_days)}")
    