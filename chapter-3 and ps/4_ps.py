#problem 1
name = input("Enter your name: ")

print("Hello, " + name + "! Welcome to the program.") #concatenates the string "Hello, " with the user input 'name' and adds a greeting message.

print("Your name has " + str(len(name)) + " characters.") #calculates the length of the user input 'name' and prints it along with a message.

print(f"Good Afternoon {name}") 


#problem 2
letter = '''Dear <|Name|>,
you are selected!
<|date|>'''

print(letter.replace("<|Name|>","nitin").replace("<|date|","24 sep 2050"))

#problem 3
name = "nitin is a good man"

print (name.find(" "))

#problem 4
letter ="Dear Nitin,\n\tThis python course is nice.\nThanks!"
print(letter)
