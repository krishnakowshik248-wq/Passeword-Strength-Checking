def check_length(password):
    if len(password) >= 8:
        return True
    else:
        return False


def check_uppercase(password):
    for ch in password:
        if ch.isupper():
            return True
    return False


def check_lowercase(password):
    for ch in password:
        if ch.islower():
            return True
    return False


def check_digit(password):
    for ch in password:
        if ch.isdigit():
            return True
    return False


def check_special_character(password):
    for ch in password:
        if not ch.isalnum():
            return True
    return False


def check_password_strength(password):
    score = 0

    if check_length(password):
        score = score + 1

    if check_uppercase(password):
        score = score + 1

    if check_lowercase(password):
        score = score + 1

    if check_digit(password):
        score = score + 1

    if check_special_character(password):
        score = score + 1

    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"


def main():
    password = input("Enter Password: ")

    print("\nLength:", end=" ")
    if check_length(password):
        print("Valid")
    else:
        print("Invalid")

    print("Uppercase:", end=" ")
    if check_uppercase(password):
        print("Yes")
    else:
        print("No")

    print("Lowercase:", end=" ")
    if check_lowercase(password):
        print("Yes")
    else:
        print("No")

    print("Number:", end=" ")
    if check_digit(password):
        print("Yes")
    else:
        print("No")

    print("Special Character:", end=" ")
    if check_special_character(password):
        print("Yes")
    else:
        print("No")

    strength = check_password_strength(password)

    print("\nPassword Strength:", strength)


main()