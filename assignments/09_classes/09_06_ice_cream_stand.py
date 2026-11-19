class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['vanilla', 'chocolate', 'strawberry']

    def display_flavors(self):
        print("Available ice cream flavors:")

        for flavor in self.flavors:
            print(flavor.title())


ice_cream = IceCreamStand("Mike's Ice Cream", "Dessert")

ice_cream.display_flavors()