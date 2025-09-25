num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))
addition = num1+num2
subraction = num1-num2
multiply = num1*num2
if num2 !=0:
    division= num1/num2
else:
    division= ("undefined")

print(f"{num1} + {num2} = {addition}")
print(f"{num1} - {num2} = {subraction}")
print(f"{num1} * {num2} = {multiply}")
print(f"{num1} / {num2} = {division}")
    
