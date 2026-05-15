# ::: FOR LOOP :::
# for i in what i want to iterate:
#     do this


# :: ex 1
# name = "Nathaniel"

# for item in name:
#     print(item)

# :: ex 2

# numbers = [1, 2, 3, 4, 5, 6]
# for number in numbers:
#     print(number)

# ::: ex 3

# todos = ["Cooking", "Grocery shopping", "Going for a run", "Going on a date"]

# if todos == [] :
#     print("No task yet")
# else:
#     for todo in todos:
#         print(todo)

# ::: RANGE :::
# for i in range(1,10,2):
#     print(i)

# students = ['John', 'Mary', "Nath", 'Badmus']

# for i in range(len(students)):
#     print(students[i])

# ::: WHILE LOOP :::
# num = 0
# while num < 10:
#     print(num)
#     num += 1

# ::: BREAK :::
# numbers = [1,2,3,4,5,6,7,8]
# for number in numbers:
#     if number == 5:
#         break
#     print(number)

# ::: COONTINUE :::
# numbers = [1,2,3,4,5,6,7,8,9]
# for number in numbers:
#     if number == 5:
#         continue
#     print(number)

# ::: CLASSWORK :::

# 1
# fruits = ["apple", "banana", "orange", "melon"]
# for fruit in fruits:
#     print(fruit)

# 2
# name = input(f"Enter your name: ")
# for i in range(6):
#     print(name) 

# 3

# number = int(input("Enter a number to factorize: "))
# fact = 1

# for i in range(1, number+1): 
#     fact *= i

# print(fact)



# ::: ASSIGNMENT :::


# 1
# number = int(input("Enter a number to multiply: "))
# for i in range (1, 13):
#     print (f"{number} * {i} = {number * i}")


# 2
# number = int(input("Enter a number to multiply: "))

# for i in range(1, number+1): 
#     print("\n")
#     for j in range(1,13):
#         print(f"{i} * {j} = {i * j}")



# :::  FOOD ORDERING APP :::

print(
    '''
    ##############################################
    # Welcome to our restaurant, here is our menu:
    ##############################################
    '''
)

menu = {
    1: ("Rice", 500),
    2: ("Beans", 200),
    3: ("Fish", 800),
    4: ("Eba", 1500),
    5: ("Fufu", 1200),
}

orders = []
total_bill = 0


# function to display our menu

def display_menu():
    for key,value in menu.items():
        print(f"{key}. {value[0]} - N{value[1]}")


while True:
    display_menu()
    try:
        choice = int(input("select a food you want: "))
        quantity = int(input("select the quantity you want: "))
    except ValueError:
        print("Invalid choice, please enter a number")
    if choice in menu:
        food_name, price =  menu[choice]
        cost = price * quantity
        total_bill += cost 
        orders.append((food_name, quantity, price, cost))

        print(f"{food_name} has been added to your order: ")
    else: 
        print("Invalid choice, please select a valid food item. ")

    order_again = input("Do you want to place another order? (yes/no): ")

    if order_again.lower() != "yes":
        break

print('''
    --------------------------------------------
    ##              YOUR ORDERS ###
    --------------------------------------------
''')

for food_name, quantity, price, cost in orders:
    print(f"{food_name} x {quantity} - N{price} - N{cost}")

print('''
    --------------TOTAL BILL--------------
    
''')

print(f"Total Bill: N{total_bill}")


# :::  PASSWORD ENTERING PROGRAM :::
# for i in range(3): # 0, 1, 2
#     chance = 2
#     enter_password = input("Enter your password: ")
#     password = "badboy782"

#     if enter_password == password:
#         print(f"Access granted, you are welcome")
#         break
#     else:
#         print(f"Access Denied, you now have {chance - i} chance left")
#         continue