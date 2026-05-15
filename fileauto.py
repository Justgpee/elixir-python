# ::: FILE HANDLING IN PYTHON :::

# ::: CREATE/WRITE
my_file = open("data.txt", "w")
my_file.write("Hello World, Welcome to python programming")


# ::: READ 
my_file = open("data.txt", "r")
content = my_file.read()
print(content)