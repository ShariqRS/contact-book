from storage import load_book, save_book 

contacts = load_book() 

while True:
    print("\n1. Add contact")
    print("2. Show all contacts")
    print("3. Quit")
    choice = input("Pick (1-3): ").strip() 

    if choice =="1":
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
        if not contacts:
            print("Empty.")
        for c in contacts:
            print(f"{c['name']} | {c['phone']} | {c['email']} | {c['category']}") 
    elif choice == "3":
        break
