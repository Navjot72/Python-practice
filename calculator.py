x=float(input("Enter first Number: "))
y=float(input("Enter second Number: "))
print("Choose the number for operation you want to perform \n 1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division \n 5. Remainder ")
choice=int(input("Enter your choice:  "))
match choice:
    case 1:
        print("Sum is ",x+y)
    case 2:
        print("Difference is ",x-y)
    case 3:
        print("Product is ",x*y)
    case 4:
        z=x/y
        print(f"Division is {z:.2f}")
    case 5:
        print("Remainder is ",x%y)
58