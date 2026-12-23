def sort_contacts(contacts):
    return sorted(contacts, key=lambda c: c.get("name", "").casefold())


def search_contacts(contacts, query):
    needle = query.strip().casefold()
    if not needle:
        return []
    return [c for c in contacts if needle in c.get("name", "").casefold()]
