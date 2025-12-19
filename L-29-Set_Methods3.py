# --------------------------------------------
# --- Set Methods ---
# --------------------------------------------
# issuperset()
# check if set one contain all elements  of another set
a = {1,2,3,4}
b = {1,2,3}
c = {1,2,3,4,5}

print(a.issuperset(b)) # True
print(a.issuperset(c)) # False

print("=" * 50)

# issubset()
# check if set one contained within another set 
 
d = {1,2,3,4}
e = {1,2,3,4,5}
f = {1,2,3}

print(d.issubset(e)) # True
print(d.issubset(f)) # False

print("=" * 50)


# isdisjoint()
# checks if two sets have no elements in common, even if one element similar the other one 

g = {"Math","Exercises","Programming"}
h  ={"Math","Exercises","Quran"}
i = {"Python","DataBase","Net Working"}

print(g.isdisjoint(h)) #False
print(g.isdisjoint(i)) #True