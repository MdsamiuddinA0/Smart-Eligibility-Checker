#Smart Eligibliity Checker
print("=== Smart Eligility checker ===")
age = int(input("Enter age :"))
student = input("Are you a student? (Yes/No) :")
# Age cataegory
if age < 13:
    print("Your a child")
elif  age < 18:
    print("Your a Teenager")
elif age < 49:
    print("Your a Adult")
else:
    print("Your a Senior Citizen")
# Voting
if age >= 18:
    print("You can vote")
else:
    print("Your not eligible for voting")
# Driving
if age >= 18:
    print("You can drive")
else:
    print("You cannot drive")
# Discount
if age > 60 or student == "yes":
    print("You can get a discount")
else:
    print("No discount")
