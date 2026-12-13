class MyName:
    """Клас, який зберігає ім'я людини."""

    total_names = 0

    def __init__(self, name=None):
        # None означає, що ім'я не передали. Тоді беремо Anonymous.
        if name is None:
            name = self.anonymous_user().name

        # Ім'я має складатися лише з літер.
        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        # Перша літера завжди велика: dmytro -> Dmytro.
        self.name = name.capitalize()
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self):
        return f"My name is {self.name}"

    @property
    def my_email(self):
        return self.create_email()

    @property
    def full_name(self):
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain="itcollege.lviv.ua"):
        return f"{self.name}@{domain}"

    def name_length(self):
        return len(self.name)

    def save_to_file(self, filename="users.txt"):
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!"):
        return f"You say: {message}"


print("Розпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", None, "dmytro")
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print("---")
    print("Передали:", name)
    print("Ім'я в об'єкті:", me.name, "| id:", me.my_id)
    print(me.whoami)
    print("Пошта:", me.my_email)
    print("Інша пошта:", me.create_email("gmail.com"))
    print("Привітання:", me.say_hello())
    print("Своє привітання:", me.say_hello("Привіт, група КН-32"))
    print("Літер у імені:", me.name_length())
    print("Повний запис:", me.full_name)
    me.save_to_file()

print("---")
print("Імен у списку:", len(names))
print("Об'єктів створено:", MyName.total_names)

try:
    MyName("Dmytro1")
except ValueError as error:
    print("Перевірка імені:", error)
