num = int(input("enter the number"))
if num > 0 and num%2 == 0:
    print(f"{num} is positive and even")
elif num > 0 and num % 2 !=0:
    print(f"{num} is postive and not even")
else:
    print(f"{num} is not positive and not even")