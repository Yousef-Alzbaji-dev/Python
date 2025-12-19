# # --------------------------------------------------------------------------
# # L-26-Set.py   
# # --------------------------------------------------------------------------

# # Not ordered and not Index 

# mySetOne = {"Ahmad",100,"Youse", 151}
# print(mySetOne)
# # print(mySetOne[0]) TypeError: 'set' object is not subscriptable

# # Slicing can't be done 

# mySetTwo = {1,2,3,4,5,6}
# # print(mySetTwo[0:3]) (TypeError: 'set' object is not subscriptable)
# print(mySetTwo)
# # Has only immutable data types

# # mySetThree = {"Osama", 100, 115.10, True, [1,2,3]}  (unhashable type: 'list')
# mySetThree = {"Osama", 100, 115.10, True, (1,2,3)}
# print(mySetThree)


# Item is Unique 
mySetFour = {1,2,"One","Osama",1,"One","Osama"} # The output is will be random and just print the Unique value 
# like : {1, 2, 'One', 'Osama'}
print(mySetFour) 
