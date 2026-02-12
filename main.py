from js import document # type: ignore

def Signing_in(event=None):
    username = document.querySelector("#Username").value #gets the text input of what ever was placed in the input of Username
    password = document.querySelector("#Password").value #likewise

    for x in password:
        if len(password) < 10:
            document.querySelector("#result").innerHTML = f"<br>Sign-in Failed! Password must be at least 10 characters long. Add atleast {10 - len(password)} more characters."
            return

    for x in username:
        if len(username) <7:
            document.querySelector("#result").innerHTML = f"<br>Sign-in failed! Username must be above 7 characters!"
            return
            
    for x in password:
        if x.isalpha():
            break
    else:
        document.querySelector("#result").innerHTML = f"<br>Sign-in failed! Password must contain at least 1 letter!"
        return

    document.querySelector("#result").innerHTML = f"Username: <b>{username}</b><br>Password: <b>{password}</b><br>Sign-in Successful! Welcome, {username}!"