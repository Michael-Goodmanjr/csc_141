class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")


restaurant1 = Restaurant("Mike's Kitchen", "American")
restaurant2 = Restaurant("Pizza Palace", "Italian")
restaurant3 = Restaurant("Tokyo Grill", "Japanese")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()