def isEvenOdd(n):
    if (n^1 == n + 1):
        return "true"
    else:
        return "false"
    


number = int(input("Enter a number: "))

if (isEvenOdd(number) == "true"):
    print("The number is even.")
else:  
        print("The number is odd.")