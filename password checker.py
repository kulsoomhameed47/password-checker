while True:
    password = input("Enter a password: ")
    if len(password) >= 8:
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
                break
        
        if has_digit:
            has_special = False
            for char in password:
                if not char.isalnum(): 
                    has_special = True
                    break
            
            if has_special:
                print("Strong Password ")
                break
            else:
                print("Medium Password - Add at least one special character.")
        
        else:
            print("Medium Password - Add at least one digit.")
    
    else:
        print("Weak Password - Must be at least 8 characters long.")