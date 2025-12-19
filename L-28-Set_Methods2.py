# -----------------------------------------------
#  --- Set Methods ----
# -----------------------------------------------

# Difference()
# show the difference elements from the first Variable 
a = {1,2,3,4,"Osama"}
b = {1,6,1,9,2,"Osama","Ali"}

print(a)
print(b.difference(a)) # we can use a - b it's the same idea
print(a) 

print("=" * 40) # Separator 

# difference_update()
#  here it's change the whole variable not just the output 
c = {1,2,3,4,"Osama"}
d = {1,6,1,9,2,"Osama","Ali"}

print(c)
c.difference_update(d) # {3, 4}
print(c) # now c = {3, 4}

print("=" * 40) # Separator 

# intersection()
#  show the similarities between the variables 

e = {1,2,3,4,5,"X","Osama"}
f = {"Osama","X",2}
print(e)
print(e.intersection(f)) # {'X', 2, 'Osama'}
print(e)

# intersection_update()
# as the same with intersection but here store the output in the variable 
g = {1,2,3,4,5,"X","Osama"}
h = {"Osama","X",2}
print(g)
g.intersection_update(h) # g = {'X', 2, 'Osama'}
print(g)

print("=" * 40) # Separator 


# symmetric_difference()
# print the elements are not similarities

i = {1,2,3,4,5,"Osama", "X" }
j = {"Osama","Zero",1,2,3,"X"}

print(i)
print(i.symmetric_difference(j)) #i ^ j 
print(i)

print("=" * 40) # Separator 
 
# symmetric_difference_update()
# print the elements are not similarities

k = {1,2,3,4,5,"Osama", "X" }
l = {"Osama","Zero",1,2,3,"X"}

print(k)
k.symmetric_difference_update(l) # k ^ l
print(k) # k = {4, 5, 'Zero'}