from directory import search_contacts, sort_contacts
from storage import load_book, save_book

contacts = load_book()

while True:
    print("\n1. Add contact")
    print("2. Show all contacts (A-Z)")
    print("3. Search by name")
    print("4. Quit")
    choice = input("Pick (1-4): ").strip()

    if choice == "1":
        contact = {
            "name": input("Name: ").strip(),
            "phone": input("Phone: ").strip(),
            "email": input("Email: ").strip(),
            "category": input("Category (family/friends/college): ").strip().lower(),
        }
        contacts.append(contact)
        save_book(contacts)
        print("Saved!")

    elif choice == "2":
        sorted_list = sort_contacts(contacts)
        if not sorted_list:
            print("Empty.")
        for c in sorted_list:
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
