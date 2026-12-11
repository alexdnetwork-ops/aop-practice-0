
lengths = list(map(int, input("Довжини колод через пробіл: ").split()))
k = int(input("Кількість потрібних шматків k: "))

min_dovg = 1
max_dovg = max(lengths)
answer = 0

while min_dovg <= max_dovg:
    mid = (min_dovg + max_dovg) // 2

    count = 0

    for length in lengths:
        count += length // mid

    if count >= k:
        answer = mid
        min_dovg = mid + 1
    else:
        max_dovg = mid - 1

print("Максимальна довжина шматка:", answer)
