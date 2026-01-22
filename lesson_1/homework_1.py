# """
# ++++++++++++++++++++++++++++++++++++++
# Классы и атрибуты
# ++++++++++++++++++++++++++++++++++++++
# ======================================
# 1. Создай класс Dog с атрибутами класса species = "canis" и legs = 4.
# Затем создай два объекта этого класса и измени у одного из них локальный атрибут.
# Проверь, как это повлияло на значения у обоих объектов.
# Убедись, что __dict__ объектов отражает изменения.

class Dog:
    """Класс Dog содержит аттрибуты: количество лап  (legs) и вид (species)"""
    species = "canis"
    legs = 4

dog_1 = Dog()
dog_2 = Dog()

dog_1.legs = 2

print(f"Dog legs: {Dog.legs}")
print(f"dog_1 legs: {dog_1.legs}")
print(f"dog_2 legs: {dog_2.legs}")

print(f"dict Dog - {Dog.__dict__}")
print(f"dict dog_1 - {dog_1.__dict__}")
print(f"dict dog_2 - {dog_2.__dict__}")

# 2. Добавь в класс Dog строку документации, описывающую его назначение.
# Затем выведи её на экран.
# После этого добавь в объект класса новые атрибуты name и age,
# а затем удали name.
# Проверь, что произойдёт при попытке снова вывести объект.name.

print(Dog.__doc__)
dog_3 = Dog()
dog_3.name = 'Белка'
dog_3.age = 3
delattr(dog_3, 'name')
# print(dog_3.name) # AttributeError: 'Dog' object has no attribute 'name'

print(f"Dog age, {dog_3.age}")

# 3. Создай класс User с атрибутами класса role = "guest" и active = True.
# С помощью функций getattr(), setattr(), hasattr() и delattr():
#
# измени значение role на "admin",
# проверь наличие active,
# добавь новый атрибут email,
# удали role.
# Убедись, что всё работает корректно, и выведи итоговое содержимое __dict__ класса User.
# """
class User:
    role = "guest"
    active = True

setattr(User,"role","admin")
print(User.role)
print(hasattr(User,'active'))
setattr(User,'email','@mail.ru')
print(User.email)
delattr(User, 'role')
print(User.__dict__)



