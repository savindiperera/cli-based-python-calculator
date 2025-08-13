def Add(a,b):
    return a + b

def Substract(a,b):
    return a - b

def Multiply(a,b):
    return a * b

def Divide(a,b):
  if b != 0:
    return a / b
  else:
      return "Error, division by 0"

print("select options: ")
print("1. Add")
print("2. Substract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4) : ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1":
    print(f"result : {Add(num1,num2)}")
elif choice == "2":
    print(f"result : {Substract(num1,num2)}")
elif choice == "3":
    print(f"result : {Multiply(num1,num2)}")
elif choice == "4":
    print(f"result : {Divide(num1,num2)}")
else:
    print("Error")
