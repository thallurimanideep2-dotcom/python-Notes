#skip multiple of 3
list1 = [1,2,3,4,5,6,]
for num in list1:
    if num %3:
        continue
    print(num)