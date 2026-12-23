from directory import (
    delete_contact_by_phone,
    find_duplicate_phones,
    search_contacts,
    sort_contacts,
)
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
    print("4. Delete contact by phone")
    print("5. Check duplicate phone numbers")
    print("6. Quit")

    try:
        choice = input("Pick (1-6): ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")
        break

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

        existing_dupes = find_duplicate_phones(contacts, target_phone=phone)
        if existing_dupes:
            names = ", ".join(c["name"] for c in existing_dupes)
            print(f"Warning: {phone} is already used by: {names}")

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
        raw_phone = input("Phone to remove: ").strip()
        kept, removed = delete_contact_by_phone(contacts, raw_phone)

        if not removed:
            print("No contact found with that phone number.")
        else:
            for c in removed:
                print(f"Found: {c['name']} | {c['phone']} | {c['category']}")
            confirm = input("Delete these? (y/N): ").strip().lower()
            if confirm == "y":
                contacts = kept
                save_book(contacts)
                print(f"Removed {len(removed)} contact(s).")
            else:
                print("Cancelled.")

    elif choice == "5":
        dupes = find_duplicate_phones(contacts)
        if not dupes:
            print("No duplicate phone numbers found.")
        else:
            for phone, entries in dupes.items():
                summary = ", ".join(f"{c['name']} ({c['category']})" for c in entries)
                print(f"{phone} -> {summary}")

    elif choice == "6":
        break

    else:
        print("Invalid option. Pick 1-6.")
