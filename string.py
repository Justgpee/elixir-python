# ::: STRING & FORMATTING :::
#first_name = "Nathaniel"
# last_name =  "Fetuga"

# print(first_name.capitalize())
# print(first_name.lower())
# print(first_name.upper())

# print(first_name.endswith("n"))
# print(first_name.startswith("N"))
# print(first_name.replace("Nathaniel", "Dave"))



first_name = "Nathaniel"
last_name =  "Fetuga"

# ::: string concatenation (+) :::
# ex.1 
# full_name = first_name + " "  last_name
# print(full_name)

# ex.2
# name = "Nathaniel " 
# print ("Hello how are you " + name)

# # ex.3
# name = "Nathaniel"
# age = str(28)
# print ("Hello " + name + " " + "how are you? are you"  + age + " years old ?")

# ::: string formatting ::: 
# ex.1 ... argument by position
# print("Hello {0} how are you doing, are you {1} years old and a {2} ?".format("Tochukwu", 28, "Student"))


# ex..2 ... argument by name
# my_name = "Tochukwu"
# my_age = 42
# my_title = "Student"
# print("Hello {name} how are you doing?, are you {age} years old and a {title} ?".format(name=my_name, age=my_age, title=my_title))


# ex..3 f - string (format string)
# name = "Tochukwu"
# age = 42
# title = "Student"
# print(f"Hello {name}, how are you doing, are you {age} years old and a {title}?")

# ::: STRING METHODS () ::::
# my_name = "tochukwu"
# #capitalize
# print(my_name.capitalize())
#upper
# print(my_name.upper())
#swap
# print(my_name.swapcase())
#len
# print(len(my_name))
#replace
# print(my_name.replace("tochukwu", "Chijioke"))
#count
# print(my_name.count("u"))
#split
# print(my_name.split())
#find
# print(my_name.find("h"))


# ::: CLASSWORK ::::

#1
# name = "Tochukwu"
# age = 42
# time = "4:30 pm"

# print(f"{name}")
# print(f"{age}")
# print(f" {name} , {age} years old, please be at school by {time}")

# 2
# string - integer
x = "Hello"
conv_data = int(x)
# print(int(x))

# float - string
# x = 1.25
# print(str(x))

#3
# fullname = "Dave Nduka"
# print(len(fullname))
# print(fullname.upper())

#4
# print(fullname.count("a"))

#5
# print(fullname.replace("Dave Nduka", "Nathaniel Nosa"))