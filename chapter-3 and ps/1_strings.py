name = "nitin"
city = 'Delhi'
studentname = '''abhishek'''

s1 = "My name is " + name + " and I live in " + city



#slicing in strings
s2 = name[0:3] # Extracts the first three characters from the string 'name'
print(s2)

s3 = name[1:4] # Extracts characters from index 1 to 3 (4 is exclusive)
print(s3)

s4 = name[2:] # Extracts characters from index 2 to the end of the string
print(s4)

s5 = name[:4] # Extracts characters from the beginning of the string up to index 3 (4 is exclusive)
print(s5)

s6 = name[-3:] # Extracts the last three characters from the string 'name'
print(s6)

s7 = name[-4:-1] # Extracts characters from index -4 to -2 (the last character is exclusive)
print(s7)