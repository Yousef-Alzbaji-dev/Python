# --------------------------------------------------------------
# --Set Methods-- 
# --------------------------------------------------------------

# Clear()

a = {1,2,3,4,5}
a.clear()
print(a)

# union()

b = {"One","Two","Three"}
c = {"Four","Five","Sex"}
#  they are the same output 
print(b | c)
print(b.union(c)) # u can add more than one like print(b.union(c, d))

# add()

d = {1,2,3,4,5}
d.add(4,5)
d.add(5)
# d.add(6,7) in this case, is an error just except on element for each addition  
print(d)

# copy()

e = {1,2,3,4,5}
f = e.copy()

print(e)
print(f)

#  here if u add anything in the first variable or the second one, the other  one won't effective 
e.add(5)
print(e)
print(f)

# remove()

g = {1,2,3,4,5}
g.remove(2) #{1,3,4,5}

#  if u enter an element it's not include it in the variable it's gonna show an error (KeyError: 8)
# g.remove(8)
print(g)


# discard()
h = {1,2,3,4,5}
h.discard(3)
print(h)

# here with discard if the number or any thing not including will ignore it opposite of remove 
h.discard(8)
print(h)


# opp()
i = {1,"one",True,2,5,8,7}
print(i.pop()) # choose randomly 

# update()
j = {9,3,4,5}
k = {"A",6,True,7,8}
j.update(k)
print(j) # as same with union 