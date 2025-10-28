"""
def add():
    a, b = map(int, input().split())
    print(a+b)
add()
"""

"""
# without arguements WITH RETURN Type
def add():
    a, b = map(int, input().split())
    return a+b
print(add())
"""

"""#with arguements without return type
def add(x:int, y:int):
    print(x+y)
a,b = map(int, input().split())
add(a,b) # actual arguements"""

"""# with arguements WITH RETURN Type
def add(x:int, y:int) -> int:
    return x+y
a,b = map(int, input().split())
print(add(a,b)) # actual arguements"""

#types of actual arguements
#1. positional arguements
#2. keyword arguements
#3. default arguements
#4. variable length arguements

"""#1. positional arguements
def hero(name, age):
    print(f"{name} is {age} years old.")
hero("Surya BhAAi", 19) #positional arguements
hero(19, "Surya BhAAi") #invalid positional arguements"""

"""#2. keyword arguements
def hero(name, age):
    print(f"{name} is {age} years old.")
hero(age=19, name="Surya BhAAi") #keyword arguements
"""

""" #write a program if x is even return true 
def is_even(x):
    if x % 2 == 0:
        return True
    return False
print(is_even(4))"""

