# Mike Goodman Jr 
# My own restaurant 
# 8/10 

class Restaurant: 
    """ Model a restaurant with OOP """
    def __init__(self, restaurant_name, cusine_type, location, price_range):
        self.restaurant_name = restaurant_name 
        self.cusine_type = cusine_type 
        self.location = location
        self.price_range = price_range 

    def describe_restaurant(self):
        print(f'The restaurant name is {self.restaurant_name}.')
        print(f'The cusine type is {self.cusine_type}.')
   
    def can_you_take_a_date(self):
        if self.price_range < 35:
            print(f" I'm sorry, but I charge alot I have a family to provide for.")
        else:
            print(f'Don\'t worry you will have enough I am genorous{self.restaurant_name}.')

ev_restaurant = Restaurant('Mike/s place', 'Hibaci', 'Baltimore', 35)
ev_restaurant.can_you_take_a_date()
