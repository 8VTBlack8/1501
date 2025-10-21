class Transport:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Autobus(Transport):
    pass

if __name__ == "__main__":
    bus_info = input("Введите информацию о автобусе в формате 'Название,Максимальная скорость,Пробег': ")
    name, max_speed, mileage = bus_info.split(',')
    max_speed = int(max_speed)
    mileage = int(mileage)

my_bus = Autobus(name, max_speed, mileage)
print(f"Название автомобиля: {my_bus.name} Скорость: {my_bus.max_speed} Пробег: {my_bus.mileage}")