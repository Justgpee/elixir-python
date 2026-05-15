
# ::: EX. 1
# try:
#     age = int(input("Enter your age: "))

#     print(age)
# except ValueError:
#     print("It can only be numbers")

# # some common errors
#     ValueError
#     TypeError
#     IndexError
#     SyntaxError
#     KeyError



# ::: EX. 2
# try:
#     a = int(input("Enter numerator: "))
#     b = int(input("Enter denominator: "))
#     result = a / b
# except ValueError:
#     print("Please enter valid numbers!")
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# else:
#     print("Result is:", result)


# ::: CLASSWORK :::

# 1
# try:
#     sales_unit = int(input("Enter units sold: "))
#     print(f"The sales department sold {sales_unit} in this period")
# except ValueError:
#     print("Invalid input, Please enter a valid number!")


# 2
# try:
#     a = int(input("Enter numerator: "))
#     b = int(input("Enter denominator: "))
#     result = a / b
#     print("Result is :", result)
# except ValueError:
#     print("Invalid entry, Please enter numbers only!")
# except ZeroDivisionError:
#     print("Cannot divide by Zero")

# 3 --------------  SIMPLE CALCULATOR --------------------
# try:
#     num1 = float(input("Enter first number: "))
#     operator = input("Enter operator: (+, -, * , /): ")
#     num2 = float(input("Enter second number: "))
    

#     if operator == "+" :
#         result = num1 + num2
#     elif operator == "-"  :
#         result = num1 - num2
#     elif operator == "*"  :
#         result = num1 * num2
#     elif operator == "/"  :
#         result = num1 / num2

#     print("Result is: ", result)
    
# except ZeroDivisionError:
#     print("Cannot divide by Zero")
# except ValueError:
#     print("Invalid input, Can only accept numbers!")


# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     num3 = int(input("Enter third number: "))
#     num4 = int(input("Enter fourth number: "))
#     result = num1 + num2 + num3 + num4
#     print("Result is: ", result)

# except ValueError: 
#     print("Invalid input, Enter a number!")

#  --------------- ASSIGNMENT ---------------------------

# 1 Program to Take a List of Numbers and Calculate the Sum

# try:
#     numbers = input("Enter numbers separated by space: ")

    # convert input into a list of integers
#     num_list = [int(num) for num in numbers.split()]

#     total = sum(num_list)

#     print("Sum is: ", total)

    
# except ValueError :
#     print("Error, Please enter only numbers.")

# int(num) converts each string into an integer.
# numbers.split() splits a string into a list.
# sum() calculates the total.
# The Square Brackets [ ] collect all converted numbers into a list.


# 2 Program to Ask for a Dictionary Key and Handle KeyError
# _5oloja = {
#     "flat1" : "Dave Nduka",
#     "flat2" : "Foluke Agbaje",
#     "flat3" : "Darlington Nwaeze",
#     "flat5" :"Ndubuisi Ezuroke",
# }
# try:
#     Enter_key = input("Enter flat number (ex: flat1, flat2....): ").lower()
#     print("Value is: ", _5oloja[Enter_key])
# except KeyError:
#     print("Accessing invalid dictionary key.")

# 3 ----------- MINI ATM PROGRAM ---------------

# print(
#     '''
#     ##############################################
#              Welcome to DAVE BANK
#     ##############################################
#     '''
# )
# try:
#     withdraw = int(input("Enter amount to withdraw (from N1000 upwards): "))
#     balance = 100000
#     if withdraw < 1000 :
#         print ("Cannot withdraw less than N1000")
#     elif withdraw <= 0 :
#         print("Cannot accept negative values, Try again.")
#     elif withdraw > balance:
#         print("Insufficient Balance.")
#     else:
        
#         balance -= withdraw
#         print(f"{withdraw} withdrawal is SUCCESSFUL! Please wait for your cash.")
#         print("Remaining balance is: ", balance)

# except ValueError:
#     print("Invalid Input")


# | Exception/Error     | Brief Explanation                                                                                  |
# | ------------------- | -------------------------------------------------------------------------------------------------- |
# | `ValueError`        | Happens when the value entered is the wrong type or format. Example: converting `"abc"` to `int`.  |
# | `TypeError`         | Happens when an operation is used on the wrong data type. Example: adding a string and an integer. |
# | `ZeroDivisionError` | Occurs when dividing a number by zero.                                                             |
# | `NameError`         | Happens when a variable is used before being defined.                                              |
# | `IndexError`        | Occurs when accessing a list index that does not exist.                                            |
# | `KeyError`          | Happens when trying to access a dictionary key that is not present.                                |
# | `FileNotFoundError` | Occurs when trying to open a file that does not exist.                                             |
# | `ImportError`       | Happens when Python cannot import a module or package.                                             |
# | `AttributeError`    | Occurs when an object does not have the attribute or method being used.                            |
# | `SyntaxError`       | Happens when Python code breaks syntax rules.                                                      |
# | `IndentationError`  | Occurs when indentation (spacing/tabbing) is incorrect.                                            |
# | `OverflowError`     | Happens when a calculation result is too large.                                                    |
# | `MemoryError`       | Occurs when the program runs out of memory.                                                        |
# | `RuntimeError`      | General error that happens while the program is running.                                           |
# | `EOFError`          | Happens when `input()` reaches end-of-file unexpectedly.                                           |
