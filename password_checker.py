password = input("Enter Your Password: ")

score = 0
suggestions = []

if(len(password) >= 8):
    score += 1
else:
    suggestions.append("Use at least 8 characters")

if(any(char.isupper() for char in password)):
    score += 1
else:
    suggestions.append("Add an uppercase letter")

if(any(char.islower() for char in password)):
    score += 1
else:
    suggestions.append("Add a lowercase letter")

if(any(char.isdigit() for char in password)):
    score += 1
else:
    suggestions.append("Add a number")

if(score <= 2):
    print("Strength: WEAK")

elif(score == 3):
    print("Strength: MEDIUM")

else:
    print("Strength: STRONG")

if suggestions:
    print("Suggestions:")
    for tip in suggestions:
        print(f"- {tip}")

else:
    print("Great job! No suggestions needed.")