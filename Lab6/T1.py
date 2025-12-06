class UserAccount:
    def __init__(self, username: str, email: str , password: str ) -> None:
        self.username: str = username
        self.email: str = email
        self.__password: str = password

    def set_password(self, new_password: str) -> None:
        self.__password = new_password

    def check_password(self, password: str) -> bool:
        return self.__password == password

# Пример
user = UserAccount("Неолег", "oleg52@icloud.com", "Oleg19001952")

print(user.check_password("827323"))
user.set_password("SlozniyParol52")
print(user.check_password("SlozniyParol52"))

