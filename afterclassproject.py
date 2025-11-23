def decimal_to_binary(n):
    return bin(n).replace("0b", "")

def binary_to_decimal(b):
    return int(b, 2)
    
num1=input("Enter a binary number:")
result1=binary_to_decimal(num1)
print("Binary ",num1," is equal to ",result1," in decimal number")
num2=int(input("Enter a decimal number:"))
result2=decimal_to_binary(num2)
print("Decimal ",num2," is equal to ",result2," in binary number")