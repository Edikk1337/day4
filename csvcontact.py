import csv

# Get contact information
name = input("Enter name: ")
phone = input("Enter phone number: ")
email = input("Enter email: ")

# Open CSV file in append mode
with open("contacts.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Save contact
    writer.writerow([name, phone, email])

print("Contact saved successfully!")