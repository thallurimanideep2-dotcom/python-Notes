numbers = [1,3,7,10,5,8]
for num in numbers:
    if num % 2 == 0:
        first_even = num 
        print(f"first even number found: {first_even}")
        break
    print(num)
else:
     print(f"first even number not found ")