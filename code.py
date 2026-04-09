a = input("Enter first binary: ")
b = input("Enter second binary: ")
result = bin(int(a, 2) + int(b, 2))[2:]
print("Result:", result)