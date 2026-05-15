# CLASSES
# class Car():
#     # # properties (nouns)
#     def __init__(self,name,tires,mirrors,seats,windows):
#         self.name = name
#         self.tires = tires
#         self.mirrors = mirrors
#         self.seats = seats
#         self.windows = windows

#     # # methods (verbs)
#     def move(self):
#         return f"{self.name} has {self.tires} tires"

# # creating/initialiizing objects
# car1 = Car("Venza", 4, 2, 8, 6)
# car2 = Car("Benz", 5, 6, 7, 8)

# # print(car1.name)
# # print(car2.seats)
# print(car2.move())

# ::: EX 2.     ---  Class Of Students -----

# creating class
# class Students:
#     def __init__(self,full_name,email,phone,age,address):
# # creating class properties
#         self.full_name = full_name
#         self.email = email
#         self.phone = phone 
#         self.age = age
#         self.address = address
    
# # creating class methods(functions)
#     def greet(self):
#         return f"Hello my name is {self.full_name} and I am {self.age} years old "
   
#     def run(self):
#         return f"Hello my name is {self.full_name} and I can run "
    

# # creating objects (i.e instances of a class)
# s1 = Students("John Bull", "johnb123@gmail.com", 2348145701285, 35, "Lagos")
# s2 = Students("Mary Dickens", "maryd23@gmail.com", 2348134601285, 52, "Enugu")

# print(s1.run())
# print(s2.address)


# class Person:
#     def __init__(self, name, email, age):
#         self.name = name
#         self.email = email
#         self.age = age
#     def greetings(self):
#         return f"My name is {self.name}. I am {self.age} years old."

# # Child Class Inheriting Parent Class

# class User(Person):
#     def __init__(self, name, email, age, sex):
#         super().__init__(name, email, age)
#         self.sex = sex

#     def gender(self):
#         return self.sex


# # creating objects
# Person1 = Person("Dave", "daverel2@gmail.com", 25)
# user1 = User("Patmic", "mrmoore782@gmail.com", 27, "F")


# print(user1.gender())

# ::: CLASSWORK :::





# class Circle:
#     pi = 3.142


# # create object
# c1 = Circle()
# print(c1.pi)


# class Planet:
# # class properties
#     shape = "sphere"
# # instance properties
#     def __init__(self, name, radius):
#         self.name = name
#         self.radius = radius
# # instance method
#     def orbit(self):
#         return f"{self.name} planet is a cool planet"
# # class method
#     @classmethod
#     def common(cls):
#         return f"all planet are {cls.shape} in shape"

# # creating an object

# p1 = Planet("Jupiter", 2000 )
# # print(p1.orbit())
# # print(p1.common())
# print(Planet.orbit())



# CLASSWORK :::

# class User:
#     def __init__(self,username, email, age, sex, location):
#         self.username = username
#         self.email = email
#         self.age = age
#         self.sex = sex
#         self.location = location

#     def wlcm_text(self):
#         return f" Welcome {self.username} from {self.location}"
    
# User1 = User("martinez900", "martinezz@gmail.com", 39, "M", "San Diego")
# User2 = User("jenna320", "jennaphc@gmail.com", 28, "F", "Houston")

# print(User1.wlcm_text())
# print(User2.wlcm_text())

# 2
class Employee:
    def __init__(self,name, age, sex, marital_status, salary):
        self.name = name
        self.age = age
        self.sex = sex
        self.marital_status = marital_status
        self.salary = salary


    def wlcm_text(self):
        return f" Employee's data as follows: {self.name,  self.age, self.sex , self.marital_status, self.salary}"
    

# Child Class Inheriting Parent Class
class FIRS(Employee):
    def __init__(self, name, age, sex, marital_status, salary, tax_id):
        super().__init__(name, age, sex, marital_status, salary)
        self.tax_id = tax_id
    
    def greeting(self):
        return f"Hello {self.name}, you have logged in with tax ID {self.tax_id}."
    
# Creating objects
emp012026 = FIRS("Dave Nduka", 27, "M", "Single", "300-500k", 44058)
emp352026 = FIRS("Kay Adeyemi", 37, "M", "Married", "450-600k", 44059)

print(emp012026.greeting())