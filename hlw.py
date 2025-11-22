n = int(input("Enter a number: "))
for i in range(n):
    print("*"*n)

    no = int(input("Enter a number: "))
    for j in range (no):
     for m in range (no):
      print("* ", end=" ")
      print(" ", end="\n")