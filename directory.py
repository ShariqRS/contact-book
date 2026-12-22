def sort_contacts(contacts):
    return sorted(contacts, key=lambda c: c["name"].lower())


def search_contacts(contacts, query):
    q = query.strip().lower()
    return [c for c in contacts if q in c["name"].lower()]
