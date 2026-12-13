import mymath
while True:
    print("\n--- MY MATH MODULE---")
    print("1.Find factorial")
    print("2.Check prime number")
    print("3.Reverse a number")
    print("4.Exit")

    choice=input("Enter your choice(1-4):")

    if choice=="1":
       num=int(input("Enter a number:"))
       print("Factorial:",mymath.factorial(num))

    elif choice=="2":
       num=int(input("Enter a number:"))
       if mymath.is_prime(num):
           print(num,"is a prime number." )
       else:  
           print(num,"is not a prime number.")

    elif choice=="3":
        num=int(input("Enter a number:"))
        print("Reversed number:", mymath.reverse_number(num))

    elif choice=="4":
        print("Exiting program.Thank you!")
        break

    else:
        print("Invalid choice.Please select 1 to 4.")





