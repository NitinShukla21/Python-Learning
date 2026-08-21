#Q.1=> write a python program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up!

hindi_words = {
    "नमस्ते": "Hello",
    "धन्यवाद": "Thank you",
    "कृपया": "Please",
    "माफ़ कीजिए": "Excuse me",
    "हाँ": "Yes",
    "नहीं": "No"
}

print("Hindi Words and their English Translations:")
for hindi, english in hindi_words.items():
    print(f"{hindi} => {english}")

while True:
    user_input = input("\nEnter a Hindi word to look up its English translation (or 'quit' to exit): ")
    if user_input == 'quit':
        break
    translation = hindi_words.get(user_input)
    if translation:
        print(f"English translation of '{user_input}': {translation}")
    else:
        print("Word not found in the dictionary.")