print("entre the pass with atleast 8 characters and atleast use one special character ")
while True:
    password =input("entre the pass: ")

    special_character  = "!@#$%^&*()_"
    has_special = False

    if len(password)>=8:
        for i in password:
            if i in special_character:
                has_special = True
                print("password is safe")
    else:
        print("plz use special characters in you password and use atleast 8 characters")
