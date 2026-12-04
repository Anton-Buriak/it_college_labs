class MyName:
    """Клас для представлення імені користувача."""

    total_names = 0

    def __init__(self, name=None) -> None:
        """Створює об'єкт користувача."""
        raw_name = name if name is not None else self.anonymous_user().name

        if not isinstance(raw_name, str) or not raw_name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = raw_name.capitalize()
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Повертає ім'я користувача у текстовому форматі."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає електронну пошту користувача."""
        return self.create_email()

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Створює email із можливим власним доменом."""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Повертає кількість літер імені."""
        return len(self.name)

    @property
    def full_name(self) -> str:
        """Повертає повну інформацію про користувача."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    @classmethod
    def anonymous_user(cls):
        """Створює користувача з іменем Anonymous."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Повертає привітання зі заданим текстом."""
        return f"You say: {message}"

    def save_to_file(self, filename="users.txt") -> None:
        """Додає повний запис користувача у файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")


print("Розпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", None, "anton")
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email()}
This is custom email: {me.create_email('example.com')}
This is static {type(MyName.say_hello)}: {me.say_hello('Вітаю на занятті з ООП!')}
This is name length: {me.name_length()} letters
This is full name: {me.full_name}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")

print(f"Кількість імен у names: {len(names)}")
print(f"Кількість елементів у all_names: {len(all_names)}")
print(f"Кількість створених об'єктів: {MyName.total_names}")

try:
    MyName("Anton123")
except ValueError as error:
    print(f"Перевірка некоректного імені: {error}")

for me in all_names.values():
    me.save_to_file()

print("Рядки об'єктів додано до users.txt")
