num = list(map(int, input().split()))

duplicated = [x for x in num for _ in range(2)]
print(*duplicated)