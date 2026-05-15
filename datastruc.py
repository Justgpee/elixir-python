# :::: LIST ::::
# fruits = [ ]
# fruits = ["apple", "orange", "pine-apple", "strawberry", "banana"]
# numbers = [1,2,3,4,5,6,7,8,9]
# mixing = ["John", "James", 25, True, 5.7, "Mariam",]

# print(fruits)
# print(type(fruits))

# ::: case study :::
# fruits = ["apple", "orange", "pine-apple", "strawberry", "banana"]

# get value
# print(fruits[3])

# get length
# print(len(fruits))

# add to a list
# fruits.append("cashew")
# print(fruits)

# remove from the list
# fruits.remove("banana")
# print(fruits)

# insert an item into index position of list
# fruits.insert(2,"plum")
# print(fruits)

# remove by position
# fruits.pop(2)
# print(fruits)

# reverse a list
# fruits.reverse()
# print(fruits)

# sort a list
# fruits.sort()
# print(fruits)

#clear s list
# fruits.clear()
# print(fruits)

# copy a list
# new_fruits = fruits.copy()
# print(new_fruits)

# count items
# print(fruits.count("banana"))

# find the items in a list
# print(fruits.index("apple"))

# extend a list
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# list1.extend(list2)
# print(list1)


# ::: CLASSWORK 2 20TH APRIL 2026

# Students = ["Dave", "Ara", "Seun", "Nathan", "Beth"]

#2
# print(len(Students))

#3
# Students.remove("Dave")
# print(Students)

#3b 
# Students.pop(3)
# print(Students)

#4 
# Students.append('Chella')
# print(Students)

# Students.insert(3, 'Chella')
# print(Students)

# 5
# print(Students[3])

# ::: TUPLES :::
# fruits = ()
# fruits = ("apple", "orange", "pine-apple", "strawberry", "banana")
# print(fruits[4])
# del fruits - you can del tuple
# print(len(fruits))

# ::: SET :::
# fruits_set = {"apple", "orange", "pine-apple", "strawberry", "banana"}
# print(fruits_set)
# print("orange" in fruits_set)
# del fruits_set
# print(fruits_set)
# fruits_set.add("grape")
# print(fruits_set)

#add multiple items to a set
# fruits_set.update(["mango", "cherry"])
# print(fruits_set)

# ::: DICTIONARY :::
# person = {key : value}

person = {
    "first_name" : "Dave",
    "last_name" : "Nduka",
    "age" : 25,
    "height" : 5.7,
    "is_married" : True,
    "skills" : ["javascript", "python", "react"],
    "shirt_size" : ("Medium", "Large")
}
# ::: ACCESSING THE VALUES IN A KEY IN DICTIONARIES
#print(person) 
# print(person["last_name"]) or print(person.get("last_name"))
# print(person["skills"][1])

# ::: ADDING A NEW KEY AND VALUE ::: 
# person["phone_number"] = +2348145701285

# ::: GETTING KEYS
# print(person.keys())

# :::  GETTING VALUES
# print(person.values())

# ::: GETTING BOTH KEYS AND ITEMS
# print(person.items())


# COPYING A DICTIONARY
# person2 = person.copy()
# person2["first_name"] = "Chijioke"
# person2["address"] = {"city" : "lagos"}
# print(person2)
# print(len(person2))


# ::: LIST OF DICTIONARY ::: starts with list [] signifying list

# students = [
#     {
#         "first_name" : "Nathaniel",
#         "age" : 26,
#         "hobbies" : ["reading", "gym", "coding", "swimming"],
#         "is_admin" : False,
#     },
#     {
#         "first_name" : "FK",
#         "age" : 23,
#         "hobbies" : ["writing", "sewing", "shopping", "doomscrolling"],
#          "is_admin" : True,
#     },
#     {
#         "first_name" : "Patricia",
#         "age" : 59,
#         "hobbies" : ["working", "cooking", "going to church", "spending time with her husband"],
#          "is_admin" : False,
#     },
# ]

# print(students[2])
# print(students[2].get("age"))
# print(students[1]["first_name"])
# print(students[2]["hobbies"][0])



# ::: CLASSWORK :::

#1

# fruits = ("apple", "orange", "pine-apple", "strawberry", "banana")
# print(fruits[4])

#2 set
# fruits_set = {"black", "orange", "blue", "lemon", "pink"}
# fruits_set.add("Gray")
# print(fruits_set)

# 3 dictionary

# Sales_rep = {
#     "Names": "Toyosi Adeojo",
#     "Age" : "26 years old",
#     "City" : "Lagos"
# }

# Sales_rep["Hobbies"] = "Online Streaming"
# print(Sales_rep)
# print(Sales_rep["Age"])

# 5 
# students  = [
#     {
#         "name" : "Emma Nduka",
#         "age" : "17 years old",
#         "class" : "SS1",
#     },
#     {
#         "name" : "Somto Nduka",
#         "age" : "22 years old",
#         "class" : "SS3",
#     },
#     {
#         "name" : "Uche Nduka",
#         "age" : "23 years old",
#         "class" : "SS3",
#     },
#     {
#         "name" : "Chijioke Nduka",
#         "age" : "27 years old",
#         "class" : "SS1",
#     }
# ]

# print(students[2]["name"])