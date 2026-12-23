from directory import search_contacts, sort_contacts
from storage import load_book, save_book
from valid import (
    is_valid_category,
    is_valid_email,
    is_valid_name,
    is_valid_phone,
    normalize_phone,
)



contacts = load_book()

while True:
    print("\n1. Add contact")
    print("2. Show all contacts (A-Z)")
    print("3. Search by name")
    print("4. Quit")
    choice = input("Pick (1-4): ").strip()

    if choice == "1":
        while True:
            name = input("Name: ").strip()
            if is_valid_name(name):
                break
            print("Name can't be empty.")

        while True:
            raw_phone = input("Phone: ").strip()
            phone = normalize_phone(raw_phone)
            if is_valid_phone(phone):
                break
            print("Invalid phone. Use 7-15 digits (optional leading +).")

        while True:
            email = input("Email: ").strip()
            if is_valid_email(email):
                break
            print("Invalid email. Example: name@example.com")

        while True:
            category = input("Category (family/friends/college): ").strip().lower()
            if is_valid_category(category):
                break
            print("Category must be family, friends, or college.")


        contact = {
         "name": name,
         "phone": phone,
         "email": email,
         "category": category,
     }
        contacts.append(contact)
        save_book(contacts)
        print("Saved!")

    elif choice == "2":
        ordered = sort_contacts(contacts)
        if not ordered:
            print("Empty.")
        for c in ordered:
            print(f"{c['name']} | {c['phone']} | {c['email']} | {c['category']}")

    elif choice == "3":
        query = input("Search name: ").strip()
        matches = search_contacts(contacts, query)
        if not matches:
            print("No matches found.")
        for c in matches:
            print(f"{c['name']} | {c['phone']} | {c['email']} | {c['category']}")

    elif choice == "4":
        break
