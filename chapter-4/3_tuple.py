a = (5, 10, 15, 20, 25) #This is a tuple, which is an immutable data structure in Python. Tuples are similar to lists, but they cannot be changed after they are created. You can access elements in a tuple using indexing, just like with lists.
print(type(a)) #Output: <class 'tuple'>

b = () #This is an empty tuple
print(type(b)) #Output: <class 'tuple'>

c = ("Hello", "World", 3, 7) #This is a tuple containing strings and integers
print(c[0]) #Output: Hello
print(c[1]) #Output: World
print(c[2]) #Output: 3
print(c[3]) #Output: 7