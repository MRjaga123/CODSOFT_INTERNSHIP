from passwords import generate_password

print("==== PASSWORD GENERATOR ====")
try:
    password_length = int(input("Enter password length: "))

    if password_length <= 0:
        print("Password length must be greater than 0.")

    else:
        password = generate_password(password_length)

        print("\nGenerated Password:")
        print(password)

except ValueError:
    print("Please enter a valid number.")
