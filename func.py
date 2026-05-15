# ::: FUNCTION ::::
# def bright():
#     return("be bright")

# bright()

# def data():
#     full_name = "Dave Nduka"
#     Age = 27
#     Gender = "Male"
#     Marital_status = "Single"
#     Email = "mrmoore782@gmail.com"
#     Phone = "08145701285"
#     return(full_name, Age, Gender, Marital_status, Email, Phone)

# data()

# def greet(name):
#     return(f"Hello how are you {name} ?")
# greet(name="Nath")

# def say_hello(name,age):
#         return(f"Hello {name} are you {age} years old")
              
# say_hello("Dave", 28)

# def say_name(name="nathaniel"):
#     return(f"hello {name}" )

# say_name("Dave")

# ::: LAMBDA

# def sum_num(num1, num2):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     return num1 + num2

# print(sum_num("num1", "num2"))


# ::: CLASSWORK :::

# def subtract_num(num1, num2):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     return num1 - num2

# print(subtract_num("num1", "num2"))

# def multiply(num1, num2):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     return num1 * num2 

# print(multiply("num1", "num2"))

# def divide(num1, num2):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     return num1 / num2 

# print(divide("num1", "num2"))

# def addition(num1, num2=1000):
#     num1 = int(input("Enter first number: "))
#     num2 = 1000
#     return num1 + num2

# print(addition(1000))


# def add_sub(num1, num2, num3):
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     num3 = int(input("Enter third number: "))
#     addition =  num1 + num2 + num3
#     subtract =  (num1 + num2) - num3

#     return (addition, subtract)

# print(add_sub("num1", "num2", "num3"))


# ::: ARGS, KWARGS, CODE OPTIMIZATION

# def calculate(*args):
#     print(args)

# calculate(10, 20, 30, 40, 50, 60, 70, 80, 90,100)

# arguments [1,4,7,9]

# def add_numbers(*args):
#     total = 0
#     for num in args:
#         # 1
#         # 4
#         # 7
#         # 9
#         # 0 += 1
#         # 1 += 4
#         # 5 += 7
#         # 12 += 9
#         total += num
#     return total

# print(add_numbers(1,4,7,9))
# print(add_numbers(1, 2, 3, 4, 5))


# def student_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")


# student_info(name="Nathaniel", age=20, course="Python")

# def user_profile(name, *args, **kwargs):
#     print("Name:", name)
#     print("Scores:")
#     for score in args:
#         print(score)
#         print("Details:")
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# user_profile("Nathaniel", 70, 80, 90,
# age=20, course="Computer Science"
# )