def add_binary(a, b):
  
    num1 = int(a, 2)
    num2 = int(b, 2)
  
    total = num1 + num2
    
    
    return bin(total)[2:]


a = input("Enter first binary number: ")
b = input("Enter second binary number: ")

result = add_binary(a, b)
print("Sum of binary numbers:", result)