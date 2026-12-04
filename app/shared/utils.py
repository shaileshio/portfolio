import secrets
import string

from slugify import slugify

ALPHABET = string.ascii_lowercase + string.digits


def generate_suffix(length: int = 4) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def generate_slug(name: str) -> str:
    return slugify(name)
