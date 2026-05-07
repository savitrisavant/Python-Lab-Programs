import re
def validate_email(email):
    pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(pattern,email):
        return "valid email"
    else:
        return "invalid email"
email=input("Enter a email:")
print(validate_email(email))