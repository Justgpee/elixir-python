# global scope variable
# a = 6

# can be called anytime

# # Local/block scope variable
# person = {
#     "b" : 9
# }

# cannot be used outside this block

# ::: CONDITIONAL STATEMENTS

# if(condition) : 
#     do this

# a = 100
# b = 200

# if(a == b):
#     print(f"{a} is equal to {b}")
# else:
#     print(f"{a} is not equal to {b}")

# number = 1

# if (number > 6):
#     print(f"{number} is greater than 6")
# elif(number > 20):
#     print(f"{number} is greater than 20")
# else: 
#     print(f"{number} is neither greater than 6 nor greater than 20")


# ::: NESTED IF

x = 6
# if(x > 2):
#     if(x < 10):
#         print(f"{x} is greater than 2 and less than 10")

# ::: USING LOGICAL OPERATORS IN CONDITIONS

# AND
# if (x > 2) and (x < 10): 
#     print(f"{x} is greater than 2 and less than 10")


# OR
# if (x < 2) or (x < 10):
#     print(f"{x} meets one of the conditions")

# NOT

# if not(x < 2) or (x < 10):
#     print(f"{x} is greater than 2 and less than 10")


# ::: CLASSWORK ::: 

# number = int(input("Enter a number: "))

# if number % 2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")


# letter = input("Enter a Letter: ").lower()
# vowels = ["a", "e", "i", "o", "u"]
# if letter in vowels : 
#     print(f"{letter} is a vowel")
# elif letter.isdigit():
#     print(f"{letter} is not an alphabet")
# else:
#     print(f"{letter} is a consonant")


# number = float(input("Enter number: "))

# if number > 0:
#     print("It is Positive")
# elif number < 0:
#     print ("It is Negative")
# else:
#     print("It is Zero")

# num1= float(input("Enter first number: "))
# num2= float(input("Enter second number: "))
# num3= float(input("Enter third number: "))

# print ("The greatest number is: ", max(num1, num2, num3))
