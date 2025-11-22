num = int(input("Enter a denary number: "))

binary = bin(num)  # converts to binary, returns string like '0b101'
print("Binary:", binary[2:])  # remove '0b' prefix
