import re

common_passwords = [
    "password", "123456", "12345678",
    "qwerty", "admin", "welcome"
]

def password_strength(password):
    score = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Number
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    # Common password check
    if password.lower() in common_passwords:
        return "Very Weak", ["This is a commonly used password."]

    # Repeated characters
    if re.search(r"(.)\1{2,}", password):
        suggestions.append("Avoid repeating the same character multiple times.")

    # Strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


password = input("Enter a password: ")

strength, suggestions = password_strength(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for item in suggestions:
        print("-", item)
else:
    print("Excellent password!")