# -----------------------------------------
# ---- Dictionary ------
# -----------------------------------------

# setdefault 
#  returns the value of a key if it exists

user = {
    "name" : "Osama"
}

print(user)
print(user.setdefault("Age" , 20))
print(user.setdefault("name" , "Yousef"))

print("_-_" * 30)

# popitem()
# print last thing update 

member = {
    "name" : "Osama",
    "skill" : "PS4"
} 

print(member)
member.update({"age" : 40})
print(member.popitem())

print("_-_" * 30)

# items()
# Returns a view of all key-value pairs as tuples, commonly used for iteration.

view = {
    "name" : "Osama",
    "skill" : "XBox"
}

allitems = view.items()
print(view)
view["age"] = 36

print(allitems)

print("_-_" * 30)

# fromkeys
# creates a new dictionary from a sequence of keys, with all keys having the same default value

a = ("MyKeyOne","MyKeyTwo","MyKeyThree","MyKeyFour")
b = "X"
c = dict.fromkeys(a,b)
print(c)
result = {key : [] for key in a}
result["MyKeyFour"] = ["one"]
print(result)