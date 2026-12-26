import re
import string


def check_length(password: str) -> bool:
    return len(password) >= 12


def check_upperkeys(password: str) -> bool:
    return any(char.isupper() for char in password)


def check_lowerkeys(password: str) -> bool:
    return any(char.islower() for char in password)


def check_numberkeys(password: str) -> bool:
    return re.search(r"[0-9]", password) is not None


def check_specialkeys(password: str) -> bool:
    return any(char in string.punctuation for char in password)


def analyze(password: str):
    checks = {
        "En az 12 karakter": check_length(password),
        "Büyük harf": check_upperkeys(password),
        "Küçük harf": check_lowerkeys(password),
        "Rakam (0-9)": check_numberkeys(password),
        "Özel karakter (ASCII)": check_specialkeys(password),
    }
    repeats = len(re.findall(r"(.)\1{2,}", password))
    score = max(0, sum(checks.values()) - repeats)
    return checks, repeats, score
