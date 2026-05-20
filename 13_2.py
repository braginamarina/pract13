class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название рестика: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")


restaurant1 = Restaurant("Додо Пицца", "Итальянская кухня")
restaurant2 = Restaurant("Кореяна","Корейская кухня")
restaurant3 = Restaurant("Токие Сити","Японская кухня")

restaurant1.describe_restaurant()
print()

restaurant2.describe_restaurant()
print()

restaurant3.describe_restaurant()

