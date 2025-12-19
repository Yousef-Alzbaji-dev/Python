# ---------------------------------------------
# ---- Dictionary ----
# ---------------------------------------------

# Dict Items Need to Be Immutable => (Number, String, Tuple) List not Allowed 


# Dictionary 

user = {
    "name" : "Yousef",
    "age"  : "40",
    "Country" : "Yemen",
    "skills"  :  ["Python","JS","DataBase"],
    "rating"  :  10.5
} 

print("Name:",user["name"], end = " Age:")
print(user.get("age")) # get as same with user[key's name]
print("The name of the skills is :", user.get("skills")[1]) # we can call by the index 
print(user.keys())
print(user.values())

print("_-_" * 40)

# Two-Dimensional Dictionary 

languages = {
    "One" : {
    "name" : "Html",
    "progress" : "80%"
    },

    "Two" : {
     "name" : "Css",
     "progress" : "90%"
    },
 
    "Three" : {
    "name" : "JS",
    "progress" : "90%" 
    },
}

print(languages)
print(languages.get("One"))
print(languages ["Two"] ["progress"])

print("_-_" * 40)

# Dictionary length

print("length is",len(languages))  # 3 
print("length is",len(user["skills"]))  # 3 

print("_-_" * 40)

# Create Dictionary From Variables 

frameworkOne = {
    "name" : "Vuejs",
    "progress" : "80%"
}

frameworkTwo = {
    "name" : "ReactJs",
    "progress" : "90%"
}

frameworkThree = {
    "name" : "Angular",
    "progress" : "95%"
}

allframeworks = {
     "one" : frameworkOne,
     "Two" : frameworkTwo,
    "Three" : frameworkThree
}

print(allframeworks)