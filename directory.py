from valid import normalize_phone


def sort_contacts(contacts):
    return sorted(contacts, key=lambda c: c.get("name", "").casefold())


def search_contacts(contacts, query):
    needle = query.strip().casefold()
    if not needle:
        return []
    return [c for c in contacts if needle in c.get("name", "").casefold()]


def find_duplicate_phones(contacts, target_phone=None):
    grouped = {}

    for c in contacts:
        key = normalize_phone(c.get("phone", ""))
        if not key:
            continue
        grouped.setdefault(key, []).append(c)

    if target_phone is not None:
        target_key = normalize_phone(target_phone)
        return grouped.get(target_key, [])

    return {phone: entries for phone, entries in grouped.items() if len(entries) > 1}


def delete_contact_by_phone(contacts, raw_phone):
    target = normalize_phone(raw_phone)
    kept = []
    removed = []

    for c in contacts:
        if normalize_phone(c.get("phone", "")) == target:
            removed.append(c)
        else:
            kept.append(c)

    return kept, removed
