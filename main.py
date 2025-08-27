def circuit(a, b, c): 
    return (a&b) | (b&c) 
num_1 = int(input("Enter first number: ")) 
num_2 = int(input("Enter second number: "))
num_3 = int(input("Enter third number: ")) 
print(circuit(num_1, num_2, num_3))