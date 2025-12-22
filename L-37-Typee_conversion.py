# -----------------------------------------
# ---- Type Conversion ----
# -----------------------------------------

# str()
print("str():")
a = 10
print(type(a))
print(type(str(a)))

print("#" * 50)

# tuple()
print("tuple():")

b = "Yousef" # str
c = [1,2,3,4] # list
d = {"A","B","C"} # set
e = {"A" : 1,"B": 2,"C" : 3} # dictionary

print(tuple(b))
print(tuple(c))
print(tuple(d))
print(tuple(e))

print("#" * 50)

# list()
print("list():")

b = "Yousef" # str
c = ("A","B","C") # tuple
d = {1,2,3,4} #set
e = {"A" : 1,"B": 2,"C" : 3} # dictionary 

print(list(b))
print(list(c))
print(list(d))
print(list(e))

print("#" * 30)

# set()

print("Set():")
b = "Yousef" # str
c = ("A","B","C") # tuple
d = [1,2,3,4] #list
e = {"A" : 1,"B": 2,"C" : 3} # dictionary 

print(list(b))
print(list(c))
print(list(d))
print(list(e))

print("#" * 30)

# dict()

print("dict():")
# b = "Yousef" # str
# can't convert from str to dict because there is not a key and value

# c = ("A","B","C") # tuple we can't convert a tuple like this to dict we have to create a key and value 
c = (("A", 1),("B", 2),("C", 3))

# d = [1,2,3,4] #list as same with a tuple 
d = [["one", 1],["two", 2],["three", 3]]

# e = {1,2,3,4} # set Here it's different because a set is unhashable, although if we use a tuple or a list it is correct.

print(dict(c))
print(dict(d))

print("#" * 30)
