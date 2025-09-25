for num in range(100,501):
    if num < 2:
        continue
    for i in range(2, int (num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num)