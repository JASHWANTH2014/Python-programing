# Basic functions
def greet():
    print("welcome to python functions!")

greet()
greet()
greet()

# 2. Greeting with name
def greet_user(name):
    print("Hello, ", name)

greet_user("Ramesh")
greet_user("Raj")
greet_user("salman")

# 3. square function
def square(num):
    return num*num

result = square(6)
print("square: ", result)
print(square(10))
print(square(100))

# maximum of two numbers
def get_max(a,b):
    if a > b:
        return a
    else:
        return b

max_value = get_max(  40, 30)
print ("maximum: ", max_value)
# calling function inside a loop
def greet_user(name):
    print("Hello, " + name + "!")

names = ["Alice", "Bob", "Charlie", "David"]
for name in names:
    greet_user(name)

# functions with defoult values -Ex.
def greet_default(name="Guest"):
    print("Hello, ", name)

greet_default()
greet_default("Ravi")
