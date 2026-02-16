from pyscript import display, document

# Account Creation
def account_creation(e):
    # Assign Variables
    document.getElementById("output").innerHTML = " "
    # Username
    username = document.getElementById("username").value
    username_length = len(username)
    # Password
    password = document.getElementById("password").value
    password_length = len(password)

    # Checking Username Length
    if username_length < 7:
        display(f"Your username is too short. Add at least {7 - username_length} more characters to proceed.", target="output")
    else:
        # Checking Password Length
        if password_length < 10:
            display(f"Your password is too short. Add at least {10 - password_length} more characters to proceed.", target="output")
        else:
            # Checking Password Letters & Numbers
            if not password.isalpha() and not password.isnumeric():
                display("Account Created.", target="output")
            else:
                display("Your password needs at least one letter and number.", target="output")