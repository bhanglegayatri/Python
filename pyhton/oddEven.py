num1 = int(input("Enter 1st numbers: "))
num2 = int(input("Enter 2nd numbers: "))
num3 = int(input("Enter 3rd numbers: "))

if(num1 > num2 and num1 > num3):    # num1 greater
    print(num1, "is greater than ",num2, num3)     
elif(num2 > num1 and num2 > num3):    # num2 greater
    print(num2, "is greater than", num1, num3)
elif(num2 == num3 and num1 == num3):   # all same numbers
    print("All numbers are same")
else:         # nums3 greater
    print(num3, "is greater than", num1, num2)


# num = float(input("Enter a number: "))

# # even or odd
# if(num % 2 == 0):
#     print(num, "is even")
# else:
#     print(num, "is odd")
