class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name


class Admin(User):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)

        self.privileges = [
            'can add post',
            'can delete post',
            'can ban user'
        ]

    def show_privileges(self):
        print("Admin privileges:")

        for privilege in self.privileges:
            print(privilege)


admin = Admin("Mike", "Smith")

admin.show_privileges()