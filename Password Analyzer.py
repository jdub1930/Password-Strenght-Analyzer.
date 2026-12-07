import string

COMMON_PASSWORDS = {
    "password", "password123", "password123!",
    "123456", "12345678", "123456789",
    "qwerty", "qwerty123", "admin", "admin123",
    "letmein", "welcome", "welcome123"
}


def has_repeats(password):
    text = password.lower()
    return any(
        text[i] == text[i + 1] == text[i + 2]
        for i in range(len(text) - 2)
    )


def has_sequence(password):
    text = password.lower()
    sequences = [
        string.ascii_lowercase,
        string.digits,
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm"
    ]

    for sequence in sequences:
        for i in range(len(sequence) - 3):
            pattern = sequence[i:i + 4]
            if pattern in text or pattern[::-1] in text:
                return True
    return False


def analyze_password(password):
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Uppercase letter": any(c.isupper() for c in password),
        "Lowercase letter": any(c.islower() for c in password),
        "Number": any(c.isdigit() for c in password),
        "Symbol": any(c in string.punctuation for c in password),
        "Not a listed common password": (
            password.lower() not in COMMON_PASSWORDS
        ),
        "No three repeated characters": not has_repeats(password),
        "No obvious four-character sequence": not has_sequence(password)
    }

    suggestions = {
        "At least 12 characters": "Use at least 12 characters.",
        "Uppercase letter": "Add an uppercase letter.",
        "Lowercase letter": "Add a lowercase letter.",
        "Number": "Add a number.",
        "Symbol": "Add a symbol.",
        "Not a listed common password": "Avoid common passwords.",
        "No three repeated characters": "Avoid three identical characters in a row.",
        "No obvious four-character sequence": "Avoid sequences like abcd or 1234."
    }

    score = sum(checks.values())

    if len(password) < 8 or password.lower() in COMMON_PASSWORDS:
        rating = "Weak"
    elif score == len(checks):
        rating = "Strong"
    elif score >= 5:
        rating = "Moderate"
    else:
        rating = "Weak"

    return rating, checks, suggestions


def main():
    print("Password Strength Analyzer")
    print("Use made-up passwords. Entries are visible but not saved.")
    print("Ratings are basic estimates, not security guarantees.")

    while True:
        password = input("\nEnter a sample password: ")

        if not password:
            print("Please enter a password.")
            continue

        rating, checks, suggestions = analyze_password(password)
        print(f"\nRating: {rating}")

        for name, passed in checks.items():
            print(f"[{'PASS' if passed else 'FAIL'}] {name}")

        print("\nSuggestions:")
        failed = [name for name, passed in checks.items() if not passed]

        if failed:
            for name in failed:
                print(f"- {suggestions[name]}")
        else:
            print("All project checks passed.")

        if input("\nCheck another? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()