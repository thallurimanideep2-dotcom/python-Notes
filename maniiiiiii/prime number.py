num = int(input("enter a number:"))
count =0
for i  in range(1,num+1):
    if(num%i==0):
        count+=1

if(count==2):
    print("the given number is a prime number")
else:
    print("the given number is not a prime number")