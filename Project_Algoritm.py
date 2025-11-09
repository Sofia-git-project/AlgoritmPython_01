

### 1. Модуль товаров (Product)


class Product:
    def __init__(self, name, price, weight, category):
        self.name = name
        self.price = price
        self.weight = weight
        self.category = category

    def __str__(self):
        return f"{self.name} (Цена: {self.price}, Вес: {self.weight}, Категория: {self.category})"

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def edit_product(self, product, name=None, price=None, weight=None, category=None):
        if name:
            product.name = name
        if price:
            product.price = price
        if weight:
            product.weight = weight
        if category:
            product.category = category

    def list_products(self):
        for product in self.products:
            print(product)

### 2. Модуль корзины (Cart)


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        self.items.append(product)

    def remove_item(self, product):
        self.items.remove(product)

    def display_cart(self):
        for item in self.items:
            print(item)

    def total_cost(self):
        return sum(item.price for item in self.items)

### 3. Модуль сортировки


def bubble_sort(arr, key=lambda x: x.price):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if key(arr[j]) > key(arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]

def insertion_sort(arr, key=lambda x: x.price):
    for i in range(1, len(arr)):
        key_item = arr[i]
        j = i - 1
        while j >=0 and key(arr[j]) > key(key_item):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key_item

def quick_sort(arr, key=lambda x: x.price):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if key(x) < key(pivot)]
    middle = [x for x in arr if key(x) == key(pivot)]
    right = [x for x in arr if key(x) > key(pivot)]
    return quick_sort(left, key) + middle + quick_sort(right, key)

def merge_sort(arr, key=lambda x: x.price):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    while left and right:
        if key(left[0]) <= key(right[0]):
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    result.extend(left or right)
    return result


### 4. Модуль пользовательского интерфейса


def main():
    product_manager = ProductManager()
    cart = Cart()

    while True:
        print("\nМеню:")
        print("1. Добавить товар")
        print("2. Удалить товар")
        print("3. Просмотреть товары")
        print("4. Добавить товар в корзину")
        print("5. Удалить товар из корзины")
        print("6. Просмотреть корзину")
        print("7. Подсчитать общую стоимость")
        print("8. Сортировать корзину")
        print("9. Выход")

        choice = input("Выберите действие: ")

        if choice == '1':
            name = input("Название товара: ")
            price = float(input("Цена товара: "))
            weight = float(input("Вес товара: "))
            category = input("Категория товара: ")
            product_manager.add_product(Product(name, price, weight, category))
        elif choice == '2':
            product_manager.list_products()
            index = int(input("Введите индекс товара для удаления: "))
            product_manager.remove_product(product_manager.products[index])
        elif choice == '3':
            product_manager.list_products()
        elif choice == '4':
            product_manager