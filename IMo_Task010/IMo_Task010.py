class Device:
    discount = 0

    def __init__(self, name, brand, price, quantity=1):
        self.name = name
        self.brand = brand
        self.price = price
        self.quantity = quantity

    def final_price(self):
        return (self.price * (100-self.discount)//100)

    def __str__(self):
        return f"{self.name} {self.brand} — {self.final_price()} руб., {self.quantity} шт."

class Store:

    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)

    def find(self, name):
        for device in self.devices:
            if device.name == name:
                return device
            return None

    def sell(self, name, count=1):
        device = self.find(name)
        if device == None:
            raise ValueError(f"Товара {device.name} нет в магазине")
        elif count <= 0:
            raise ValueError("Количество для продажи должно быть положительным")
        elif device.quantity < count:
            raise ValueError(f"{device.name}: в наличии только {device.quantity} шт.")
        
        device.quantity -= count
        return device.final_price() * count

    def in_stock(self):
        result = []
        for device in self.devices:
            if device.quantity > 0:
                result.append(device)
        return result

    def transfer(self, name, other):
        device = self.device.find(name)
        if device == None:
            raise ValueError(f"Товара {name} нет в магазине")
        other.add(device)
        self.devices.remove(name)

    def __str__(self):
        return f"{self.name}: товаров {len(self.devices)}"


def main():
    store = Store("ТехноМир")
    store.add(Device("Смартфон", "Samsung", 30000, 5))
    store.add(Device("Ноутбук", "Lenovo", 65000, 2))
    store.add(Device("Наушники", "Sony", 8000, 10))
    store.add(Device("Телевизор", "LG", 45000, 3))
    store.add(Device("Планшет", "Apple", 55000))

    print(store)
    print("\nТовары по цене:")
    for device in sorted(store.devices, key=lambda device: device.final_price()):
        print(" ", device)

    print("\nТовары по бренду:")
    for device in sorted(store.devices, key=lambda device: device.brand):
        print(" ", device)

    total = store.sell("Наушники", 3)
    print(f"\nПродали наушники, к оплате: {total} руб.")
    total = store.sell("Планшет")
    print(f"Продали планшет, к оплате: {total} руб.")

    print()
    for name in ["Планшет", "Фотоаппарат"]:
        try:
            store.sell(name)
        except ValueError as error:
            print(f"Ошибка: {error}")

    print("\nВ наличии:")
    for device in sorted(store.in_stock(), key=lambda device: device.name):
        print(" ", device)

    Device.discount = 20
    print(f"\nЧёрная пятница, скидка {Device.discount}%")
    total = store.sell("Смартфон", 2)
    print(f"Продали два смартфона, к оплате: {total} руб.")

    store_2 = Store("ТехноМир на Ленина")
    store.transfer("Телевизор", store_2)

    print()
    print(store)
    print(store_2)
    for device in store_2.devices:
        print(" ", device)