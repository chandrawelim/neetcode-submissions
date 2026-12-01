class PasswordManager:
    def __init__(self, pwd: str):
        self.__pass = pwd
    
    def verify_password(self, passed: str) -> bool:
        if self.__pass == passed:
            return True
        else:
            return False




# Don't modify the code below this line
my_password = PasswordManager("secret123")
print(my_password.verify_password("secret123"))  # Should print: True
print(my_password.verify_password("wrong"))      # Should print: False
