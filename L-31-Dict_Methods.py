# ---------------------------------------------
# ----- Dictionary Methods -----
# ---------------------------------------------

# clear()
user = {
    "name" : "Yousef"
}

print(user)
user.clear()
print(user)

print('=' * 50)

# update()

employees = {
    "name" : ["Ahmad","Ali"]
} 
print(employees)
employees["salary"] = [5000,6000] 
employees.update({"age" : [20,30]})
print(employees)

print('=' * 50)

# copy()

main = {
    "name" : "Basem"
}

b = main.copy()
print(b)
main.update({"skills" : "Solve problem"})
print(main)
print(b)

print('=' * 50)

# Keys & values 

print(employees.keys())
print(employees.values())