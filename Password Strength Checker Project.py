
password = input("Enter your password: ")

length = len(password)

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)

score = 0

if length >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1

print("\nPassword Strength:")

if score <= 2:
    print("Weak Password")
elif score <= 4:
    print("Medium Password")
else:
    print("Strong Password")


print("\nPassword Security Suggestions:")

if length < 8:
    print("- Use at least 8 characters.")

if not has_upper:
    print("- Add at least one uppercase letter.")

if not has_lower:
    print("- Add at least one lowercase letter.")

if not has_digit:
    print("- Add at least one number.")

if not has_special:
    print("- Add at least one special character.")

if score == 5:
    print("Great! All basic password requirements are met.")
