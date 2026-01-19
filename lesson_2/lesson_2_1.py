class Animal:
    color = "red"
    paws = 4

    def set_color(self, color):
        self.color = color
        print("Установка цвета")

    def get_color(self):
        return self.color


animal = Animal()
# print(animal.get_color())
# print(animal.color)
# print(animal.__dict__)
#
# animal.set_color("blue")
# print(animal.color)
# print(animal.get_color())

animal.set_color("blue")
result = getattr(animal, "get_color")
print(result())
print(animal.__dict__)