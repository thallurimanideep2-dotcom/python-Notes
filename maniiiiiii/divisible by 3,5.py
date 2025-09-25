num = int(input("enter the number:"))
if (num % 3 == 0) and (num % 5 == 0):
    print("divisible by both 3 & 5")
elif(num % 3 == 0) or (num % 5 == 0):
    print("divisible by 3 or 5 (but not both)")
else:
    print("not divisible by 3 & 5")