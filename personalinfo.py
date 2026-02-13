# ==================================================
# Personal Information Manager (Advanced Version)
# Author: Mohammed Imdadulla
# Description:
# A Python program that stores and displays
# personal information with validation.
# ==================================================

# Welcome Section
print("=" * 60)
print("          PERSONAL INFORMATION MANAGER")
print("=" * 60)
print()

# -------------------------------
# Static Information Section
# -------------------------------

name = "Mohammed Imdadulla"
city = "Hyderabad"
hobby = "Learning Programming"
profession = "Computer Science Student"

# -------------------------------
# Dynamic User Input Section
# -------------------------------

print("Please enter the following details:")
print("-" * 50)

# Age input with validation
while True:
    user_age = input("Enter your age: ").strip()
    if user_age.isdigit():
        user_age = int(user_age)
        break
    else:
        print("❌ Please enter a valid number for age!")

# Gender input
gender = input("Enter your gender: ").strip()
while gender == "":
    print("❌ Gender cannot be empty!")
    gender = input("Enter your gender: ").strip()

# Email input
email = input("Enter your email address: ").strip()
while "@" not in email or email == "":
    print("❌ Please enter a valid email!")
    email = input("Enter your email address: ").strip()

# Phone number input
phone = input("Enter your phone number: ").strip()
while not phone.isdigit() or len(phone) < 10:
    print("❌ Please enter a valid phone number!")
    phone = input("Enter your phone number: ").strip()

# Favorite things
favorite_food = input("What's your favorite food? ").strip()
while favorite_food == "":
    print("❌ Input cannot be empty!")
    favorite_food = input("What's your favorite food? ").strip()

favorite_color = input("What's your favorite color? ").strip()
while favorite_color == "":
    print("❌ Input cannot be empty!")
    favorite_color = input("What's your favorite color? ").strip()

# -------------------------------
# Processing Section
# -------------------------------

age_in_months = user_age * 12
age_in_days = user_age * 365

# -------------------------------
# Output Section
# -------------------------------

print()
print("=" * 60)
print("                PERSONAL PROFILE")
print("=" * 60)
print()

print(f"👤 Name: {name}")
print(f"🏙️ City: {city}")
print(f"🎯 Hobby: {hobby}")
print(f"💼 Profession: {profession}")
print()
print(f"🎂 Age: {user_age} years")
print(f"📅 Age in Months: {age_in_months}")
print(f"📆 Age in Days: {age_in_days}")
print(f"🚻 Gender: {gender.title()}")
print(f"📧 Email: {email.lower()}")
print(f"📱 Phone: {phone}")
print()
print(f"🍕 Favorite Food: {favorite_food.title()}")
print(f"🎨 Favorite Color: {favorite_color.title()}")
print()

print("=" * 60)
print("Thank you for using the Personal Information Manager!")
print("=" * 60)
