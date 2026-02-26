
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product):
        self.items.append(product)
        print("Товар добавлен")

    def remove(self, name):
        for product in self.items:
            if product.name == name:
                self.items.remove(product)
                print("Товар удалён")
                return
        print("Товар не найден")

    def get_total(self):
        total = 0
        for product in self.items:
            total += product.price
        return total

    def show(self):
        if not self.items:
            print("Корзина пустая")
        else:
            for product in self.items:
                print(product.name, "-", product.price)
            print("Итого:", self.get_total())

    def clear(self):
        self.items = []
        print("Корзина очищена")

    def checkout(self):
        if not self.items:
            print("Корзина пустая")
        else:
            print("Заказ оформлен!")
            print("Сумма к оплате:", self.get_total())
            self.clear()


class Shop:
    def __init__(self):
        self.products = [
            Product("яблоко", 50),
            Product("банан", 30),
            Product("хлеб", 40),
            Product("молоко", 60)
        ]

    def show_products(self):
        print("Товары:")
        for product in self.products:
            print(product.name, "-", product.price)

    def get_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None


class User:
    def __init__(self, name):
        self.name = name
        self.cart = Cart()
        self.history = []

    def add_history(self, text):
        self.history.append(text)


class StoreApp:
    def __init__(self):
        name = input("Введите имя: ")
        self.user = User(name)
        self.shop = Shop()
        self.is_running = True

    def start(self):
        print("Добро пожаловать")

        while self.is_running:
            print("\n1 - Показать товары")
            print("2 - Добавить товар")
            print("3 - Показать корзину")
            print("4 - Удалить товар")
            print("5 - Очистить корзину")
            print("6 - Оформить заказ")
            print("0 - Выход")

            choice = input("Выберите действие: ")

            if choice == "1":
                self.Shop.show_products()

            elif choice == "2":
                name = input("Введите название товара: ")
                product = self.shop.get_product(name)
                if product:
                    self.user.cart.add(product)
                else:
                    print("Нет такого товара")

            elif choice == "3":
                self.user.cart.show()

            elif choice == "4":
                name = input("Введите название товара: ")
                self.user.cart.remove(name)

            elif choice == "5":
                self.user.cart.clear()

            elif choice == "6":
                self.user.cart.checkout()

            elif choice == "0":
                print("Выход из программы")
                self.is_running = False

            else:
                print("Неверный выбор")


app = StoreApp()
app.start()