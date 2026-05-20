class Restaurant():
    def __init__(self, restaurant_name, cuisine_type, rating = 0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print(f"Название рестика: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
        print(f"Рейтинг: {self.rating}")

    def open_restaurant(self):
        print(f"Рестик: {self.restaurant_name} открыт!")


    def update_rating(self, new_rating):
        self.rating = new_rating
        print(f"Новый рейтинг: {self.rating}")


restaurant = Restaurant("Вкусно и точка", "Амеркан", 3.0)

restaurant.describe_restaurant()
restaurant.update_rating(2.5)
restaurant.describe_restaurant()