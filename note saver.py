title = input("Enter note title:")
text = input("Enter your note:")

with open(title + ".txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Note saved successfully")