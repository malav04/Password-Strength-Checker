import re

print("====== Password Strength Checker ======")

password = input("Enter Password: ")

score = 0

# Length Check
if len(password) >= 8:
    score += 1

# Uppercase Check
if re.search("[A-Z]", password):
    score += 1

# Lowercase Check
if re.search("[a-z]", password):
    score += 1

# Number Check
if re.search("[0-9]", password):
    score += 1

# Special Character Check
if re.search("[!@#$%^&*]", password):
    score += 1

# Result
print("\nPassword Strength:")

if score <= 2:
    print("Weak Password")
elif score == 3 or score == 4:
    print("Medium Password")
else:
    print("Strong Password")

# Suggestions
print("\nSuggestions:")

if len(password) < 8:
    print("- Password should be at least 8 characters long.")

if not re.search("[A-Z]", password):
    print("- Add one uppercase letter.")

if not re.search("[a-z]", password):
    print("- Add one lowercase letter.")

if not re.search("[0-9]", password):
    print("- Add one number.")

if not re.search("[!@#$%^&*]", password):
    print("- Add one special character.")

if score == 5:
    print("Great! Your password is secure.")