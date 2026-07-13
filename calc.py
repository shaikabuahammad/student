def add(a, b): 
    return a + b
def sub(a, b): 
    return a - b
def mul(a, b): 
    return a * b
def div(a, b): 
    return a / b
while(1):
    print("Simple Calculator")
    print("1.Add\t2.Sub\t3.Multiply\t4.Divide\t5.Close")
    choice = input("Enter your choice: ")
    if choice == '1':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print(f"Result: {add(x, y)}")
    elif choice == '2':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print(f"Result: {sub(x, y)}")
    elif choice == '3':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print(f"Result: {mul(x, y)}")
    elif choice == '4':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print(f"Result: {div(x, y)}")
    elif choice == '5': 
        break
    else: 
        print("Invalid Input")
