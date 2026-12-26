import hashlib

password = input("Enter password: ")

has_length = len(password) >= 8
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(not c.isalnum() for c in password)

score = sum([has_length, has_upper, has_lower, has_digit, has_special])

print(f"\nScore: {score}/5")

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

if not has_length:
    print("- Add at least 8 characters")
if not has_upper:
    print("- Add an uppercase letter")
if not has_lower:
    print("- Add a lowercase letter")
if not has_digit:
    print("- Add a number")
if not has_special:
    print("- Add a special character (e.g., !@#$%)")

hashed=hashlib.sha256(password.encode()).hexdigest()
print("Hashed Password:",hashed)
