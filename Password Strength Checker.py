
def lenCheck(password, rating):
    if len(password) > 11:
        rating += 2
    elif len(password) >7:
        rating +=1
    return(password, rating)

def characterType(password, rating):
    character = 0
    for char in password:
        if char.isalpha() == True:
            if char.islower() == True:
                character += 1
            else:
                character += 2
        elif char.isdigit() == True:
            character += 2
        else:
            character += 3
    if character > 18:
        rating += 2
    elif character > 10:
        rating += 1
    return(password, rating)

def obviousCheck(password, rating):
    commonPassword = ["123456","admin","12345678","123456789","1234","12345","password",
                      "123","Aa123456","1234567890","1234567","123123","111111","Password",
                      "12345678910","password123","Password123","qwerty","letmein","abc123"]
    if password in commonPassword:
        rating = 0
    return(password, rating)


print("Enter Password to Check")
password=str(input())
rating = 0
password, rating = lenCheck(password, rating)
password, rating = characterType(password, rating)
password, rating = obviousCheck(password, rating)
print("--------------------")
print(password)
print("--------------------")
if rating == 0:
    print("Very Weak")
elif rating == 1:
    print("Weak")
elif rating == 2:
    print("Moderate")
elif rating == 3:
    print("Strong")
else:
    print("Very Strong")
print("--------------------")
                      
    
                
           
        
    
    
