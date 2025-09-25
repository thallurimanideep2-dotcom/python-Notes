#for loop - sum of positive integers
n = int(input("Enter a  integer: "))
total = 0
for i in range(1, n + 1):
    total += i
    print("sum of First", n, "postive integers is:", total)    