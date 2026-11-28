password = input("Enter Your Password: ")

score = 0

if(len(password) >= 8):
    score += 1

if(any(char.isupper() for char in password)):
    score += 1

if(any(char.islower() for char in password)):
    score += 1

if(any(char.isdigit() for char in password)):
    score += 1

if(score <= 2):
    print("Password Strength: Weak")

elif(score == 3):
    print("Password Strength: Medium")

else:
    print("Password Strength: Strong")