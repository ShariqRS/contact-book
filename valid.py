import re

VALID_CATEGORIES = {"family", "friends", "college"}
PHONE_RE = re.compile(r"^\+?\d{7,15}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_name(name: str) -> bool:
    return bool(name.strip())


def normalize_phone(phone: str) -> str:
    cleaned = re.sub(r"[ \-\(\)]", "", phone.strip())
    if cleaned.startswith("+"):
        return "+" + re.sub(r"\D", "", cleaned[1:])
    return re.sub(r"\D", "", cleaned)


def is_valid_phone(phone: str) -> bool:
    return bool(PHONE_RE.match(normalize_phone(phone)))


def is_valid_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email.strip()))


def is_valid_category(category: str) -> bool:
    return category.strip().lower() in VALID_CATEGORIES
