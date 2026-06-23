import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add new contact
def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("✅ Contact Added Successfully!")


# View all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n===== CONTACT LIST =====")
    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print(f"Name  : {contact['name']}")
        print(f"Phone : {contact['phone']}")
        print(f"Email : {contact['email']}")


# Search contact
def search_contact(contacts):
    search = input("Enter name to search: ").lower()

    found = False

    for contact in contacts:
        if search in contact["name"].lower():
            print("\nContact Found!")
            print(f"Name  : {contact['name']}")
            print(f"Phone : {contact['phone']}")
            print(f"Email : {contact['email']}")
            found = True

    if not found:
        print("❌ Contact not found.")


# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            print("Thank you for using Contact Manager!")
            break

        else:
            print("Invalid Choice. Try Again.")


if __name__ == "__main__":
    main()